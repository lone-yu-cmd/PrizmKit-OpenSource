# Contributing to PrizmKit

Thank you for improving PrizmKit. Contributions should preserve the platform-neutral lifecycle protocol and keep each skill independently understandable.

## Repository Structure

```text
PrizmKit-OpenSource/
├── <skill-name>/
│   ├── SKILL.md
│   ├── assets/
│   ├── references/
│   ├── scripts/
│   └── tests/        # optional skill-local tests
├── README.md
├── README.zh-CN.md
├── WORKFLOW-STATE.md
└── scripts/
```

## Lifecycle Invariants

Formal requirements use this fixed order:

```text
plan → implement → code-review → test → retrospective → committer
```

A pull request must not introduce a path that silently skips a formal lifecycle stage.

Additional invariants:

- `prizmkit` is framework introduction and navigation, not an execution coordinator.
- `prizmkit-init` is a recommended soft prerequisite.
- `prizmkit-prizm-docs` is independent documentation management.
- `prizmkit-deploy` is an independent post-development entry point.
- L1 skills must not require L2 planners, launchers, workflows, or the autonomous pipeline runtime.
- Main-Agent code review repairs occur before the full test stage.
- A production-affecting repair after `TEST_FAIL` returns through code review.
- A test-infrastructure-only repair may return directly to testing.
- `TEST_BLOCKED` pauses without speculative production edits.
- Outer automatic repair is limited to three rounds.
- A local commit requires a preview and user confirmation.

## Platform-Neutral Writing

Describe semantic capabilities, execution topology, resource limits, and failure boundaries. Do not use a platform-specific tool, agent, command, or workflow name as a protocol identifier, allowlist, or prohibition list.

Platform names may appear as non-exhaustive examples.

## Skill Changes

1. Edit the owning skill's `SKILL.md`, assets, references, scripts, and tests together.
2. Keep `${SKILL_DIR}` references inside the owning skill directory.
3. Update both README language versions when public behavior changes.
4. Update `WORKFLOW-STATE.md` when stage states, repair routing, or handoff fields change.
5. Add or update tests for executable scripts and lifecycle contracts.
6. Do not commit generated caches or bytecode.

## Validation

Run the release validator with a compatible Python 3 interpreter (`python -B` or `py -3 -B` on Windows; `python3 -B` on macOS/Linux). Passing `-B` prevents Python from creating `__pycache__` bytecode files, which the release validator rejects:

```bash
# macOS / Linux
python3 -B scripts/validate_release.py

# Windows (PowerShell / cmd.exe)
python -B scripts/validate_release.py
```

If you add or update skill-local Python tests under `<skill-name>/tests/`, run them with double quotes around the file pattern so the command works identically in POSIX shells, PowerShell, and Windows `cmd.exe`:

```bash
# Replace <python3> with your platform Python 3 command (e.g. python3, python, or py -3)
<python3> -B -m unittest discover -s <skill-name>/tests -p "test_*.py"
```

When modifying bundled scripts (`prizmkit-code-review/scripts/render_review_report.py` or `prizmkit-deploy/scripts/validate-deploy-artifact.py`), verify their CLI contracts in a temporary directory outside the repository so no untracked files or bytecode caches remain in the working tree.

## Pull Requests

A pull request should include:

- the behavior or documentation problem;
- the proposed semantic change;
- affected skills and handoffs;
- compatibility implications;
- validation commands and results;
- synchronized English and Chinese user documentation when applicable.

Keep changes focused. Do not bundle unrelated skill behavior changes into one pull request.

## Security Reports

Do not disclose vulnerabilities or secrets in a public issue. Follow [SECURITY.md](SECURITY.md).

## License

By contributing, you agree that your contribution is licensed under the repository's MIT License.
