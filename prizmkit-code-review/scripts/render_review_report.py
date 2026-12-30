#!/usr/bin/env python3
"""Initialize and append validated sections to review-report.md."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

VERDICTS = {"PASS", "NEEDS_FIXES"}
EVENTS = {
    "scope-classification",
    "main-review-round",
    "repair-verification",
    "independent-review-round",
    "independent-adjudication",
    "independent-review-downgrade",
    "final-verification",
}
REVIEWER_RESULTS = {
    "NO_CORRECTION_NEEDED",
    "CORRECTION_NEEDED",
    "REVIEW_BLOCKED",
}
ADJUDICATION_DECISIONS = {"accepted", "rejected", "unresolved"}
RECHECK_STATES = {"yes", "no", "not applicable"}
ROUND_CONTINUATION_MODES = {"native", "replacement"}
DOWNGRADE_CONTINUATION_MODES = {"native", "replacement", "mixed", "not-applicable"}
FINAL_HEADING = "## Final Result"
STATUS_IN_PROGRESS = "## Status: IN_PROGRESS"
STATUS_COMPLETED = "## Status: COMPLETED"


class ReportStateError(ValueError):
    """Raised when an operation would produce an invalid report lifecycle."""


def _require_object(data: Any) -> dict[str, Any]:
    if not isinstance(data, dict):
        raise ReportStateError("input must be a JSON object")
    return data


def _require_text(data: dict[str, Any], name: str) -> str:
    value = data.get(name)
    if not isinstance(value, str) or not value.strip():
        raise ReportStateError(f"{name} must be a non-empty string")
    return value.strip()


def _require_count(data: dict[str, Any], name: str, *, maximum: int | None = None) -> int:
    value = data.get(name)
    if not isinstance(value, int) or isinstance(value, bool) or value < 0:
        raise ReportStateError(f"{name} must be a non-negative integer")
    if maximum is not None and value > maximum:
        raise ReportStateError(f"{name} cannot exceed {maximum}")
    return value


def _require_text_list(data: dict[str, Any], name: str) -> list[str]:
    value = data.get(name)
    if not isinstance(value, list):
        raise ReportStateError(f"{name} must be an array of strings")
    normalized: list[str] = []
    for item in value:
        if not isinstance(item, str) or not item.strip():
            raise ReportStateError(f"{name} must contain only non-empty strings")
        text = item.strip()
        if text in normalized:
            raise ReportStateError(f"{name} must not contain duplicates")
        normalized.append(text)
    return normalized


def _render_path_list(paths: list[str]) -> list[str]:
    return [f"  - {path}" for path in paths] if paths else ["  - None."]


def _report_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8-sig")
    except FileNotFoundError as error:
        raise ReportStateError("report must be initialized before append") from error


def _ensure_appendable(path: Path) -> None:
    text = _report_text(path)
    if FINAL_HEADING in text:
        raise ReportStateError("cannot append after Final Result")
    if STATUS_IN_PROGRESS not in text:
        raise ReportStateError("report is not an initialized in-progress execution")


def _ensure_unique_independent_response(path: Path, response: int) -> None:
    heading = f"## Independent Review Round {response}"
    if heading in _report_text(path):
        raise ReportStateError(f"independent response {response} was already recorded")


def _append_section(path: Path, section: str) -> None:
    with path.open("a", encoding="utf-8", newline="\n") as report:
        report.write(section.rstrip() + "\n\n")


def initialize_report(path: Path) -> None:
    """Start a new execution and remove stale prior execution content."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as report:
        report.write(f"# Review Report\n\n{STATUS_IN_PROGRESS}\n\n")


def _render_event(data: dict[str, Any]) -> str:
    event = data.get("event")
    if event not in EVENTS:
        raise ReportStateError(f"event has invalid value: {event!r}")

    if event == "scope-classification":
        in_scope = _require_text_list(data, "in_scope_paths")
        lines = [
            "## Review Scope",
            "",
            "- Git-Visible Paths:",
            *_render_path_list(in_scope),
        ]
        if "active_rule_source" in data:
            active_rule_source = _require_text(data, "active_rule_source")
            if "\n" in active_rule_source or "\r" in active_rule_source:
                raise ReportStateError("active_rule_source must be a single-line string")
            lines.append(f"- Active Rule Source: {active_rule_source}")
        return "\n".join(lines)

    if event == "main-review-round":
        round_number = _require_count(data, "round", maximum=10)
        if round_number < 1:
            raise ReportStateError("round must be at least 1")
        findings = _require_count(data, "findings")
        accepted = _require_count(data, "accepted")
        rejected = _require_count(data, "rejected")
        unresolved = _require_count(data, "unresolved")
        if accepted + rejected + unresolved != findings:
            raise ReportStateError(
                "accepted + rejected + unresolved must equal findings"
            )
        lines = [
            f"## Main Review Round {round_number}",
            "",
            "- Status: COMPLETED",
            f"- Findings: {findings}",
            f"- Accepted: {accepted}",
            f"- Rejected: {rejected}",
            f"- Unresolved: {unresolved}",
            f"- Next: {_require_text(data, 'next')}",
        ]
        raw_items = data.get("items")
        if raw_items is not None:
            if not isinstance(raw_items, list):
                raise ReportStateError("items must be an array of finding objects")
            for item in raw_items:
                obj = _require_object(item)
                target = _require_text(obj, "target")
                decision = _require_text(obj, "decision")
                if decision not in ADJUDICATION_DECISIONS:
                    raise ReportStateError(f"item decision has invalid value: {decision!r}")
                problem = _require_text(obj, "problem")
                evidence = _require_text(obj, "evidence")
                lines.append(
                    f"- Finding: [{decision}] {target} — {problem} (Evidence: {evidence})"
                )
        return "\n".join(lines)

    if event == "repair-verification":
        return "\n".join(
            [
                "## Repair Verification",
                "",
                f"- Fixed Findings: {_require_count(data, 'fixed_findings')}",
                f"- Verification: {_require_text(data, 'verification')}",
                f"- Next: {_require_text(data, 'next')}",
            ]
        )

    if event == "independent-review-round":
        response = _require_count(data, "response", maximum=5)
        if response < 1:
            raise ReportStateError("response must be at least 1")
        capability_basis = _require_text(data, "capability_basis")
        continuation_mode = _require_text(data, "continuation_mode")
        if continuation_mode not in ROUND_CONTINUATION_MODES:
            raise ReportStateError(
                f"continuation_mode has invalid value: {continuation_mode!r}"
            )
        reviewer_replacements = _require_count(
            data, "reviewer_replacements", maximum=1
        )
        result = _require_text(data, "result")
        if result not in REVIEWER_RESULTS:
            raise ReportStateError(f"result has invalid value: {result!r}")
        corrections = _require_count(data, "corrections")
        accepted = _require_count(data, "accepted")
        rejected = _require_count(data, "rejected")
        unresolved = _require_count(data, "unresolved")
        if accepted + rejected + unresolved != corrections:
            raise ReportStateError(
                "accepted + rejected + unresolved must equal corrections"
            )
        if result == "NO_CORRECTION_NEEDED" and corrections:
            raise ReportStateError(
                "NO_CORRECTION_NEEDED requires zero corrections"
            )
        if result == "CORRECTION_NEEDED" and not corrections:
            raise ReportStateError(
                "CORRECTION_NEEDED requires at least one correction"
            )
        if result == "REVIEW_BLOCKED" and not unresolved:
            raise ReportStateError("REVIEW_BLOCKED requires an unresolved correction")
        return "\n".join(
            [
                f"## Independent Review Round {response}",
                "",
                "- Capability Gate: ENABLED",
                f"- Capability Basis: {capability_basis}",
                f"- Continuation Mode: {continuation_mode}",
                f"- Reviewer Replacements: {reviewer_replacements}",
                f"- Result: {result}",
                f"- Corrections: {corrections}",
                f"- Accepted: {accepted}",
                f"- Rejected: {rejected}",
                f"- Unresolved: {unresolved}",
                f"- Next: {_require_text(data, 'next')}",
            ]
        )

    if event == "independent-adjudication":
        decision = _require_text(data, "decision")
        if decision not in ADJUDICATION_DECISIONS:
            raise ReportStateError(f"decision has invalid value: {decision!r}")
        return "\n".join(
            [
                "## Independent Adjudication",
                "",
                f"- Correction: {_require_text(data, 'correction')}",
                f"- Decision: {decision}",
                f"- Evidence: {_require_text(data, 'evidence')}",
                f"- Modification: {_require_text(data, 'modification')}",
            ]
        )

    if event == "independent-review-downgrade":
        capability_basis = _require_text(data, "capability_basis")
        continuation_mode = _require_text(data, "continuation_mode")
        if continuation_mode not in DOWNGRADE_CONTINUATION_MODES:
            raise ReportStateError(
                f"continuation_mode has invalid value: {continuation_mode!r}"
            )
        reviewer_replacements = _require_count(
            data, "reviewer_replacements", maximum=1
        )
        rechecked = _require_text(data, "final_state_independently_rechecked")
        if rechecked not in RECHECK_STATES:
            raise ReportStateError(
                "final_state_independently_rechecked has invalid value: "
                f"{rechecked!r}"
            )
        return "\n".join(
            [
                "## Independent Review Downgrade",
                "",
                f"- Reason: {_require_text(data, 'reason')}",
                f"- Capability Basis: {capability_basis}",
                f"- Continuation Mode: {continuation_mode}",
                f"- Reviewer Replacements: {reviewer_replacements}",
                f"- Fallback: {_require_text(data, 'fallback')}",
                f"- Final State Independently Rechecked: {rechecked}",
            ]
        )

    status = _require_text(data, "status")
    if status not in {"COMPLETED", "FAILED"}:
        raise ReportStateError(f"status has invalid value: {status!r}")
    return "\n".join(
        [
            "## Final Verification",
            "",
            f"- Status: {status}",
            f"- Evidence: {_require_text(data, 'evidence')}",
        ]
    )


def append_event(path: Path, data: Any) -> None:
    """Append one validated progress event or an atomic array of events."""
    _ensure_appendable(path)
    if isinstance(data, list):
        if not data:
            raise ReportStateError("event array must not be empty")
        items = [_require_object(item) for item in data]
    else:
        items = [_require_object(data)]

    seen_responses: set[int] = set()
    sections: list[str] = []
    for item in items:
        if item.get("event") == "independent-review-round":
            response = _require_count(item, "response", maximum=5)
            if response < 1:
                raise ReportStateError("response must be at least 1")
            _ensure_unique_independent_response(path, response)
            if response in seen_responses:
                raise ReportStateError(
                    f"independent response {response} was already recorded"
                )
            seen_responses.add(response)
        sections.append(_render_event(item))

    _append_section(path, "\n\n".join(sections))


def append_final_result(path: Path, data: Any) -> None:
    """Append the sole terminal result for the current execution."""
    _ensure_appendable(path)
    valid = _require_object(data)
    verdict = valid.get("verdict")
    if verdict not in VERDICTS:
        raise ReportStateError(f"verdict has invalid value: {verdict!r}")
    main_rounds = _require_count(valid, "main_review_rounds", maximum=10)
    accepted = _require_count(valid, "accepted_findings")
    fixed = _require_count(valid, "fixed_findings")
    rejected = _require_count(valid, "rejected_findings")
    unresolved = _require_count(valid, "unresolved_findings")
    if fixed > accepted:
        raise ReportStateError("fixed_findings cannot exceed accepted_findings")
    if verdict == "PASS" and (unresolved or fixed != accepted):
        raise ReportStateError(
            "PASS requires every accepted finding fixed and no unresolved findings"
        )
    if verdict == "NEEDS_FIXES" and not unresolved and fixed == accepted:
        raise ReportStateError(
            "NEEDS_FIXES requires an unfixed accepted or unresolved finding"
        )
    report_text = _report_text(path)
    if verdict == "PASS" and "## Final Verification" in report_text:
        last_verification = report_text.rsplit("## Final Verification", 1)[1]
        last_verification_block = last_verification.split("\n## ", 1)[0]
        if "- Status: FAILED" in last_verification_block:
            raise ReportStateError(
                "PASS cannot be declared when Final Verification status is FAILED"
            )

    section = "\n".join(
        [
            FINAL_HEADING,
            "",
            f"- Verdict: {verdict}",
            f"- Main Review Rounds: {main_rounds}",
            f"- Accepted Findings: {accepted}",
            f"- Fixed Findings: {fixed}",
            f"- Rejected Findings: {rejected}",
            f"- Unresolved Findings: {unresolved}",
            f"- Summary: {_require_text(valid, 'summary')}",
        ]
    )
    updated = report_text.replace(
        STATUS_IN_PROGRESS, f"{STATUS_COMPLETED} ({verdict})", 1
    )
    if updated and not updated.endswith("\n"):
        updated += "\n"
    updated += section.rstrip() + "\n\n"
    with path.open("w", encoding="utf-8", newline="\n") as report:
        report.write(updated)


def _read_json_input() -> Any:
    buf = getattr(sys.stdin, "buffer", None)
    if buf is not None:
        try:
            raw_text = buf.read().decode("utf-8-sig")
        except UnicodeError as error:
            raise ReportStateError(f"invalid UTF-8 input: {error}") from error
    else:
        raw_text = sys.stdin.read().lstrip("\ufeff")
    try:
        return json.loads(raw_text)
    except json.JSONDecodeError as error:
        raise ReportStateError(f"invalid JSON input: {error}") from error


class _ReportArgumentParser(argparse.ArgumentParser):
    """Argument parser emitting positional-path guidance on CLI misuse."""

    def error(self, message: str) -> None:
        self.print_usage(sys.stderr)
        sys.stderr.write(
            "Usage: render_review_report.py {init|append|finalize} <report_path> "
            "(positional path only; never --report or --input; pipe JSON event or "
            "non-empty event array to stdin for append/finalize)\n"
            "Valid append events: scope-classification, main-review-round, "
            "repair-verification, independent-review-round, "
            "independent-adjudication, independent-review-downgrade, "
            "final-verification\n"
        )
        self.exit(2, f"{self.prog}: error: {message}\n")


def parse_args() -> argparse.Namespace:
    parser = _ReportArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    for command in ("init", "append", "finalize"):
        subparser = subparsers.add_parser(command)
        subparser.add_argument("report", type=Path)
    return parser.parse_args()


def _configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if callable(reconfigure):
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except (OSError, ValueError):
                pass


def main() -> int:
    _configure_stdio()
    args = parse_args()
    try:
        if args.command == "init":
            initialize_report(args.report)
        elif args.command == "append":
            append_event(args.report, _read_json_input())
        else:
            append_final_result(args.report, _read_json_input())
    except (OSError, ReportStateError, KeyError, UnicodeError) as error:
        print(json.dumps({"error": str(error)}, sort_keys=True))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
