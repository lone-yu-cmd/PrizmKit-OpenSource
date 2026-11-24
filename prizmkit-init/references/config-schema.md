# config.json Schema — Tech Stack Fields

## Merge Strategy

Handles re-init without losing user edits:

- Read existing `config.json` if present
- If `tech_stack` field exists AND `_auto_detected` is `false` or absent:
  → **SKIP** — user has manually configured tech stack, preserve their settings
- Always update `detected_layers` with fresh observed layer-detection results on every init run — detection is based on code that exists, independent of whether `.prizmkit/rules/<layer>-rules.md` files exist.
- If `tech_stack` field exists AND `_auto_detected` is `true`:
  → **MERGE** — overwrite auto-detected values with new detection results, but preserve any keys the user added manually (keys not in the new detection result). Overwrite `detected_layers` with new observed results.
- If `tech_stack` field does NOT exist:
  → **WRITE** full detected tech stack with `"_auto_detected": true` and write `detected_layers` from observed layer detection.
- Only include fields that were actually detected (no empty/null values)

## Field Definitions

| Field | Type | Description |
|-------|------|-------------|
| `adoption_mode` | string | `"passive"` \| `"advisory"` \| `"active"` |
| `platform` | string | Installed host metadata: a single id (`codebuddy`, `claude`, `codex`, `pi`, `cursor`, `antigravity`), a canonical comma-separated subset such as `claude,antigravity`, or the six-name form `codebuddy,claude,codex,pi,cursor,antigravity`. It records installation, not a canonical behavior allowlist. Input alias `all` expands to the six names on write. |
| `tech_stack` | object | Detected or user-provided tech stack |
| `tech_stack._auto_detected` | boolean | `true` if auto-detected, `false` if user-provided |
| `detected_layers` | string[] | Development layers observed in the project. Written by prizmkit-init Phase 4.5. Values: `frontend` / `backend` / `database` / `mobile`. Empty only when no layers are observed. Always refreshed from code; active project rules are determined solely by exact existence of `.prizmkit/rules/<layer>-rules.md`. |

New writes must use a single host id, a canonical comma-separated subset, or the six concrete names. `all` is an installer input alias only. `both` is not a supported value.

## Examples

Fullstack project:
```json
{
  "adoption_mode": "passive",
  "platform": "claude",
  "detected_layers": ["frontend", "backend", "database"],
  "tech_stack": {
    "language": "TypeScript",
    "runtime": "Node.js 20",
    "frontend_framework": "React",
    "frontend_styling": "Tailwind CSS",
    "backend_framework": "Express.js",
    "database": "PostgreSQL",
    "orm": "Prisma",
    "testing": "Vitest",
    "bundler": "Vite",
    "project_type": "fullstack",
    "_auto_detected": true
  }
}
```

Pure Python backend:
```json
{
  "adoption_mode": "passive",
  "platform": "claude",
  "tech_stack": {
    "language": "Python",
    "runtime": "Python >=3.11",
    "backend_framework": "FastAPI",
    "database": "PostgreSQL",
    "orm": "SQLAlchemy",
    "testing": "pytest",
    "project_type": "backend",
    "_auto_detected": true
  },
  "detected_layers": ["backend", "database"]
}
```
