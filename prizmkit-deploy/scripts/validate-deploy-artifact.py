#!/usr/bin/env python3
"""Validate PrizmKit Deploy v2 artifacts through one deterministic entry point.

This read-only standard-library validator loads the shipped JSON Schema, checks its
structural subset and cross-field rules, binds Profile records to their filenames,
and emits only bounded stable codes plus JSON paths.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import stat
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

MAX_INPUT_BYTES = 1024 * 1024
MAX_ERRORS = 50
SUPPORTED_SCHEMA_DIALECT = "https://json-schema.org/draft/2020-12/schema"
SCHEMA_FILES = {
    "declaration": "deployment-declaration-schema.json",
    "record": "deploy-record-schema.json",
}
SUPPORTED_SCHEMA_KEYWORDS = {
    "$defs",
    "$id",
    "$ref",
    "$schema",
    "additionalProperties",
    "allOf",
    "const",
    "contains",
    "description",
    "else",
    "enum",
    "if",
    "items",
    "maxItems",
    "maxLength",
    "maximum",
    "minItems",
    "minLength",
    "minimum",
    "not",
    "oneOf",
    "pattern",
    "properties",
    "required",
    "then",
    "title",
    "type",
    "uniqueItems",
}
FORBIDDEN_FIELDS = {
    "value",
    "secret_value",
    "password",
    "token",
    "private_key",
    "connection_string",
    "raw_output",
    "raw_logs",
}
_SAFE_KEY = re.compile(r"^[A-Za-z_][A-Za-z0-9_]{0,63}$")
_DRIVE_PREFIX = re.compile(r"^[A-Za-z]:")


class DuplicateKeyError(ValueError):
    """Raised for a duplicate object key without retaining its content."""


@dataclass(frozen=True, order=True)
class ValidationError:
    code: str
    path: str

    def as_dict(self) -> dict[str, str]:
        return {"code": self.code, "path": self.path}


class ErrorCollector:
    """Collect a bounded deterministic set of non-sensitive diagnostics."""

    def __init__(self) -> None:
        self._errors: set[ValidationError] = set()

    def add(self, code: str, path: str) -> None:
        if len(self._errors) < MAX_ERRORS:
            self._errors.add(ValidationError(code=code, path=path))

    @property
    def full(self) -> bool:
        return len(self._errors) >= MAX_ERRORS

    def result(self) -> list[dict[str, str]]:
        return [error.as_dict() for error in sorted(self._errors)]


def _strict_object(pairs: Sequence[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise DuplicateKeyError("duplicate JSON key")
        result[key] = value
    return result


def _reject_json_constant(_value: str) -> None:
    raise ValueError("non-standard JSON constant")


def _load_json(path: Path) -> tuple[Any | None, list[dict[str, str]]]:
    try:
        metadata = path.lstat()
    except OSError:
        return None, [{"code": "INPUT_UNREADABLE", "path": "$"}]
    if path.is_symlink() or not stat.S_ISREG(metadata.st_mode):
        return None, [{"code": "INPUT_NOT_REGULAR_FILE", "path": "$"}]
    if metadata.st_size > MAX_INPUT_BYTES:
        return None, [{"code": "INPUT_TOO_LARGE", "path": "$"}]
    try:
        content = path.read_text(encoding="utf-8-sig")
        return json.loads(
            content,
            object_pairs_hook=_strict_object,
            parse_constant=_reject_json_constant,
        ), []
    except DuplicateKeyError:
        return None, [{"code": "DUPLICATE_KEY", "path": "$"}]
    except (OSError, UnicodeError, ValueError, RecursionError):
        return None, [{"code": "INVALID_JSON", "path": "$"}]


def _load_schema(kind: str) -> Mapping[str, Any] | None:
    schema_path = (
        Path(__file__).resolve().parent.parent / "references" / SCHEMA_FILES[kind]
    )
    schema, load_errors = _load_json(schema_path)
    if load_errors or not isinstance(schema, Mapping):
        return None
    return schema


def _json_path(path: str, key: str) -> str:
    return f"{path}.{key}" if _SAFE_KEY.fullmatch(key) else f"{path}.[unknown]"


def _json_equal(left: Any, right: Any) -> bool:
    if isinstance(left, bool) or isinstance(right, bool):
        return isinstance(left, bool) and isinstance(right, bool) and left == right
    if isinstance(left, (int, float)) and isinstance(right, (int, float)):
        return left == right
    if isinstance(left, Mapping) and isinstance(right, Mapping):
        return left.keys() == right.keys() and all(
            _json_equal(left[key], right[key]) for key in left
        )
    if isinstance(left, list) and isinstance(right, list):
        return len(left) == len(right) and all(
            _json_equal(left_item, right_item)
            for left_item, right_item in zip(left, right)
        )
    return type(left) is type(right) and left == right


def _matches_type(value: Any, expected: str) -> bool:
    if expected == "null":
        return value is None
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "object":
        return isinstance(value, Mapping)
    if expected == "array":
        return isinstance(value, list)
    if expected == "string":
        return isinstance(value, str)
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected == "integer":
        integer = isinstance(value, int) and not isinstance(value, bool)
        integral_number = isinstance(value, float) and value.is_integer()
        return integer or integral_number
    return False


def _resolve_local_ref(root: Mapping[str, Any], reference: Any) -> Mapping[str, Any]:
    if not isinstance(reference, str) or not reference.startswith("#/"):
        raise KeyError("unsupported schema reference")
    current: Any = root
    for encoded_part in reference[2:].split("/"):
        part = encoded_part.replace("~1", "/").replace("~0", "~")
        if not isinstance(current, Mapping) or part not in current:
            raise KeyError("unresolved schema reference")
        current = current[part]
    if not isinstance(current, Mapping):
        raise KeyError("schema reference is not an object")
    return current


def _schema_contract_supported(
    schema: Mapping[str, Any], root: Mapping[str, Any]
) -> bool:
    if any(key not in SUPPORTED_SCHEMA_KEYWORDS for key in schema):
        return False
    if "$ref" in schema:
        try:
            _resolve_local_ref(root, schema["$ref"])
        except KeyError:
            return False
    for container_name in ("properties", "$defs"):
        container = schema.get(container_name, {})
        if not isinstance(container, Mapping) or any(
            not isinstance(child, Mapping)
            or not _schema_contract_supported(child, root)
            for child in container.values()
        ):
            return False
    for child_name in (
        "additionalProperties",
        "contains",
        "else",
        "if",
        "items",
        "not",
        "then",
    ):
        child = schema.get(child_name)
        if isinstance(child, Mapping) and not _schema_contract_supported(child, root):
            return False
    for children_name in ("allOf", "oneOf"):
        children = schema.get(children_name)
        if children is None:
            continue
        if not isinstance(children, list) or any(
            not isinstance(child, Mapping)
            or not _schema_contract_supported(child, root)
            for child in children
        ):
            return False
    return True


def _schema_matches(
    value: Any,
    schema: Mapping[str, Any],
    root: Mapping[str, Any],
    path: str,
    errors: ErrorCollector,
) -> bool:
    """Evaluate the JSON Schema keywords used by the two shipped closed schemas."""
    if errors.full:
        return False
    valid = True

    if "$ref" in schema:
        try:
            referenced = _resolve_local_ref(root, schema["$ref"])
        except KeyError:
            errors.add("SCHEMA_CONTRACT_INVALID", "$schema")
            return False
        if not _schema_matches(value, referenced, root, path, errors):
            valid = False

    expected_types = schema.get("type")
    if expected_types is not None:
        if isinstance(expected_types, str):
            expected_types = [expected_types]
        if not isinstance(expected_types, list) or not any(
            isinstance(expected, str) and _matches_type(value, expected)
            for expected in expected_types
        ):
            errors.add("SCHEMA_TYPE", path)
            return False

    if "const" in schema and not _json_equal(value, schema["const"]):
        errors.add("SCHEMA_CONST", path)
        valid = False
    if "enum" in schema and not any(
        _json_equal(value, candidate) for candidate in schema["enum"]
    ):
        errors.add("SCHEMA_ENUM", path)
        valid = False

    if "oneOf" in schema:
        branches = schema["oneOf"]
        matches = 0
        if isinstance(branches, list):
            for branch in branches:
                probe = ErrorCollector()
                if isinstance(branch, Mapping) and _schema_matches(
                    value, branch, root, path, probe
                ):
                    matches += 1
        if matches != 1:
            errors.add("SCHEMA_ONE_OF", path)
            valid = False

    for branch in schema.get("allOf", ()):
        if not isinstance(branch, Mapping):
            errors.add("SCHEMA_CONTRACT_INVALID", "$schema")
            valid = False
        elif not _schema_matches(value, branch, root, path, errors):
            valid = False

    condition = schema.get("if")
    if isinstance(condition, Mapping):
        probe = ErrorCollector()
        selected = (
            "then"
            if _schema_matches(value, condition, root, path, probe)
            else "else"
        )
        branch = schema.get(selected)
        if isinstance(branch, Mapping) and not _schema_matches(
            value, branch, root, path, errors
        ):
            valid = False

    negated = schema.get("not")
    if isinstance(negated, Mapping):
        probe = ErrorCollector()
        if _schema_matches(value, negated, root, path, probe):
            errors.add("SCHEMA_NOT", path)
            valid = False

    contains = schema.get("contains")
    if isinstance(value, list) and isinstance(contains, Mapping):
        if not any(
            _schema_matches(item, contains, root, f"{path}[{index}]", ErrorCollector())
            for index, item in enumerate(value)
        ):
            errors.add("SCHEMA_CONTAINS", path)
            valid = False

    if isinstance(value, Mapping):
        properties = schema.get("properties", {})
        if not isinstance(properties, Mapping):
            errors.add("SCHEMA_CONTRACT_INVALID", "$schema")
            return False
        required = schema.get("required", ())
        if isinstance(required, list):
            for key in required:
                if isinstance(key, str) and key not in value:
                    errors.add("SCHEMA_REQUIRED", _json_path(path, key))
                    valid = False
        for key, child in value.items():
            child_schema = properties.get(key)
            child_path = _json_path(path, str(key))
            if isinstance(child_schema, Mapping):
                if not _schema_matches(child, child_schema, root, child_path, errors):
                    valid = False
                continue
            additional = schema.get("additionalProperties", True)
            if additional is False:
                errors.add("SCHEMA_ADDITIONAL_PROPERTY", f"{path}.[unknown]")
                valid = False
            elif isinstance(additional, Mapping) and not _schema_matches(
                child, additional, root, child_path, errors
            ):
                valid = False

    if isinstance(value, list):
        minimum_items = schema.get("minItems")
        maximum_items = schema.get("maxItems")
        if isinstance(minimum_items, int) and len(value) < minimum_items:
            errors.add("SCHEMA_MIN_ITEMS", path)
            valid = False
        if isinstance(maximum_items, int) and len(value) > maximum_items:
            errors.add("SCHEMA_MAX_ITEMS", path)
            valid = False
        if schema.get("uniqueItems") is True:
            for index, item in enumerate(value):
                if any(_json_equal(item, previous) for previous in value[:index]):
                    errors.add("SCHEMA_UNIQUE_ITEMS", f"{path}[{index}]")
                    valid = False
                    if errors.full:
                        break
        item_schema = schema.get("items")
        if isinstance(item_schema, Mapping):
            for index, item in enumerate(value):
                if errors.full:
                    valid = False
                    break
                if not _schema_matches(
                    item, item_schema, root, f"{path}[{index}]", errors
                ):
                    valid = False

    if isinstance(value, str):
        minimum_length = schema.get("minLength")
        maximum_length = schema.get("maxLength")
        if isinstance(minimum_length, int) and len(value) < minimum_length:
            errors.add("SCHEMA_MIN_LENGTH", path)
            valid = False
        if isinstance(maximum_length, int) and len(value) > maximum_length:
            errors.add("SCHEMA_MAX_LENGTH", path)
            valid = False
        pattern = schema.get("pattern")
        if isinstance(pattern, str):
            try:
                matches = re.search(pattern, value) is not None
            except re.error:
                errors.add("SCHEMA_CONTRACT_INVALID", "$schema")
                return False
            if not matches:
                errors.add("SCHEMA_PATTERN", path)
                valid = False

    if isinstance(value, (int, float)) and not isinstance(value, bool):
        minimum = schema.get("minimum")
        maximum = schema.get("maximum")
        if isinstance(minimum, (int, float)) and value < minimum:
            errors.add("SCHEMA_MINIMUM", path)
            valid = False
        if isinstance(maximum, (int, float)) and value > maximum:
            errors.add("SCHEMA_MAXIMUM", path)
            valid = False

    return valid


def _iter_list(value: Any) -> Iterable[tuple[int, Any]]:
    if isinstance(value, list):
        return enumerate(value)
    return ()


def _is_project_relative_path(value: Any) -> bool:
    if not isinstance(value, str) or not value or len(value) > 512:
        return False
    if value.startswith("/") or _DRIVE_PREFIX.match(value) or "\\" in value:
        return False
    if any(unicodedata.category(character) in {"Cc", "Cs"} for character in value):
        return False
    return all(part not in {"", ".", ".."} for part in value.split("/"))


def _check_path_list(value: Any, path: str, errors: ErrorCollector) -> None:
    for index, item in _iter_list(value):
        if not _is_project_relative_path(item):
            errors.add("UNSAFE_MANAGED_PATH", f"{path}[{index}]")


def _check_forbidden_fields(value: Any, errors: ErrorCollector) -> None:
    pending: list[tuple[Any, str]] = [(value, "$")]
    while pending:
        current, current_path = pending.pop()
        if isinstance(current, Mapping):
            for key, child in current.items():
                child_path = (
                    f"{current_path}.{key}"
                    if _SAFE_KEY.fullmatch(str(key))
                    else f"{current_path}.[unknown]"
                )
                if str(key).lower() in FORBIDDEN_FIELDS:
                    errors.add("FORBIDDEN_SENSITIVE_FIELD", child_path)
                pending.append((child, child_path))
        elif isinstance(current, list):
            pending.extend(
                (child, f"{current_path}[{index}]")
                for index, child in enumerate(current)
            )


def _actual_entry_name(input_path: Path) -> str:
    name = input_path.name
    if not name:
        return name
    try:
        entries = os.listdir(input_path.parent)
    except OSError:
        return name
    if name in entries:
        return name
    lowered = name.casefold()
    for entry in entries:
        if entry.casefold() == lowered:
            return entry
    return name


def _check_profile_file_identity(
    value: Any, input_path: Path, errors: ErrorCollector
) -> None:
    if not isinstance(value, Mapping):
        return
    profile = value.get("profile")
    profile_id = profile.get("id") if isinstance(profile, Mapping) else None
    if isinstance(profile_id, str):
        expected_name = f"{profile_id}.json"
        if (
            input_path.name != expected_name
            or _actual_entry_name(input_path) != expected_name
        ):
            errors.add("PROFILE_FILE_ID_MISMATCH", "$.profile.id")


def _unique_identities(
    value: Any,
    path: str,
    field: str,
    code: str,
    errors: ErrorCollector,
) -> set[str]:
    seen: set[str] = set()
    for index, item in _iter_list(value):
        if not isinstance(item, Mapping):
            continue
        identity = item.get(field)
        if not isinstance(identity, str):
            continue
        if identity in seen:
            errors.add(code, f"{path}[{index}].{field}")
        seen.add(identity)
    return seen


def _check_result(value: Any, path: str, errors: ErrorCollector) -> None:
    if not isinstance(value, Mapping):
        return
    verification = value.get("verification")
    names = _unique_identities(
        verification,
        f"{path}.verification",
        "name",
        "DUPLICATE_VERIFICATION_OBSERVATION",
        errors,
    )
    if isinstance(verification, list) and not names:
        errors.add("EMPTY_VERIFICATION", f"{path}.verification")

    status = value.get("status")
    next_actions = value.get("next_actions")
    if status == "WAITING_USER" and (
        not isinstance(next_actions, list) or len(next_actions) != 1
    ):
        errors.add(
            "WAITING_USER_EXACTLY_ONE_NEXT_ACTION",
            f"{path}.next_actions",
        )

    if status != "SUCCEEDED":
        return
    for index, item in _iter_list(verification):
        if (
            isinstance(item, Mapping)
            and item.get("required") is True
            and item.get("status") != "PASSED"
        ):
            errors.add(
                "SUCCEEDED_REQUIRED_OBSERVATION_NOT_PASSED",
                f"{path}.verification[{index}]",
            )
    desired = value.get("desired_release")
    if desired is not None and value.get("live_release") != desired:
        errors.add("SUCCEEDED_RELEASE_MISMATCH", f"{path}.live_release")


def _validate_record(data: Any, errors: ErrorCollector) -> None:
    if not isinstance(data, Mapping):
        errors.add("ROOT_NOT_OBJECT", "$")
        return

    _unique_identities(
        data.get("secret_references"),
        "$.secret_references",
        "name",
        "DUPLICATE_SECRET_REFERENCE",
        errors,
    )
    latest = data.get("latest_result")
    _check_result(latest, "$.latest_result", errors)

    recovery = data.get("recovery")
    if not isinstance(latest, Mapping) and recovery is not None:
        errors.add("ORPHAN_RECOVERY", "$.recovery")
    if isinstance(latest, Mapping):
        status = latest.get("status")
        if status == "WAITING_USER" and not isinstance(recovery, Mapping):
            errors.add("WAITING_USER_RECOVERY_REQUIRED", "$.recovery")
        if status in {"SUCCEEDED", "FAILED"} and recovery is not None:
            errors.add("TERMINAL_RECOVERY_FORBIDDEN", "$.recovery")
        if status == "WAITING_USER" and isinstance(recovery, Mapping):
            if recovery.get("operation") != latest.get("operation"):
                errors.add("RECOVERY_OPERATION_MISMATCH", "$.recovery.operation")
            if recovery.get("desired_release") != latest.get("desired_release"):
                errors.add(
                    "RECOVERY_DESIRED_RELEASE_MISMATCH",
                    "$.recovery.desired_release",
                )
            next_actions = latest.get("next_actions")
            pending_action = recovery.get("pending_action")
            pending_text = (
                pending_action.get("action")
                if isinstance(pending_action, Mapping)
                else None
            )
            if (
                isinstance(next_actions, list)
                and len(next_actions) == 1
                and next_actions[0] != pending_text
            ):
                errors.add(
                    "WAITING_USER_ACTION_MISMATCH",
                    "$.recovery.pending_action.action",
                )

    current = data.get("current")
    if (
        isinstance(latest, Mapping)
        and latest.get("status") == "SUCCEEDED"
        and isinstance(current, Mapping)
        and latest.get("desired_release") is not None
        and current.get("release_identity") != latest.get("desired_release")
    ):
        errors.add("CURRENT_RELEASE_MISMATCH", "$.current.release_identity")


def _validate_declaration(data: Any, errors: ErrorCollector) -> None:
    if not isinstance(data, Mapping):
        errors.add("ROOT_NOT_OBJECT", "$")
        return

    _check_path_list(data.get("native_config_files"), "$.native_config_files", errors)
    profiles_value = data.get("profiles")
    profiles = _unique_identities(
        profiles_value,
        "$.profiles",
        "id",
        "DUPLICATE_PROFILE_ID",
        errors,
    )
    for index, profile in _iter_list(profiles_value):
        if isinstance(profile, Mapping):
            _check_path_list(
                profile.get("native_config_files"),
                f"$.profiles[{index}].native_config_files",
                errors,
            )
    default_profile = data.get("default_profile")
    if isinstance(default_profile, str) and default_profile not in profiles:
        errors.add("DANGLING_DEFAULT_PROFILE", "$.default_profile")

    _unique_identities(
        data.get("secret_references"),
        "$.secret_references",
        "name",
        "DUPLICATE_SECRET_REFERENCE",
        errors,
    )


def validate(
    kind: str,
    data: Any,
    input_path: Path,
    schema: Mapping[str, Any],
) -> list[dict[str, str]]:
    errors = ErrorCollector()
    _schema_matches(data, schema, schema, "$", errors)
    _check_forbidden_fields(data, errors)
    if kind == "record":
        _check_profile_file_identity(data, input_path, errors)
        _validate_record(data, errors)
    else:
        _validate_declaration(data, errors)
    return errors.result()


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Validate one PrizmKit Deploy v2 artifact completely."
    )
    parser.add_argument("--kind", choices=("record", "declaration"), required=True)
    parser.add_argument("path", type=Path)
    return parser


def _configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if callable(reconfigure):
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except (OSError, ValueError):
                pass


def main(argv: Sequence[str] | None = None) -> int:
    _configure_stdio()
    args = _parser().parse_args(argv)
    data, load_errors = _load_json(args.path)
    schema = _load_schema(args.kind)
    if load_errors:
        errors = load_errors
    elif schema is None:
        errors = [{"code": "SCHEMA_CONTRACT_UNAVAILABLE", "path": "$schema"}]
    elif (
        schema.get("$schema") != SUPPORTED_SCHEMA_DIALECT
        or not _schema_contract_supported(schema, schema)
    ):
        errors = [{"code": "SCHEMA_CONTRACT_UNSUPPORTED", "path": "$schema"}]
    else:
        errors = validate(args.kind, data, args.path, schema)
    print(
        json.dumps(
            {"valid": not errors, "errors": errors},
            ensure_ascii=False,
            separators=(",", ":"),
        )
    )
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
