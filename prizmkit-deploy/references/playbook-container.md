# Container Deployment Playbook

Use this playbook when an observed image or multi-service container controller owns the selected environment.

## Discovery

Read the current image build file, compose/orchestration configuration, service dependencies, ports, health definitions, volumes, networks, Secret references, and controller executable/version. Docker, Compose, Podman, and compatible tools are non-exhaustive examples.

Render or validate configuration through the installed controller when supported; for example, use `docker compose config` only when current help and project configuration prove that command.

## Build and Handoff

1. Build or reuse one image identity for the fixed Release and observed toolchain.
2. Inventory exact project-owned containers, images, networks, candidates, rollback units, and persistent volumes.
3. When coexistence is supported, start a candidate without disturbing old live, verify it, then switch the native selector.
4. When only in-place replacement exists, disclose bounded downtime and continue inside the standard deployment envelope.
5. Verify Release identity, replicas, ports, required health, and live routing.
6. Remove only exact superseded, failed, and temporary project-owned resources.

Never use global image, volume, or system pruning as deployment cleanup. Persistent volumes and shared networks are not superseded application runtime.

## Repair and Operations

Repair project-owned build context, image configuration, compose syntax, service startup, port mapping, and health configuration when evidence proves a bounded defect. Use native scoped status, logs, restart, and rollback commands with observed service and project identities.

For local environments, recommend native watch, file synchronization, or incremental rebuild when supported instead of remote CI/CD.
