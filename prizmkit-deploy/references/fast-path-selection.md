# Evidence-Driven Deployment Fast Paths

Use this reference after interpreting the operation and candidate environment, before deriving deployment actions. The resolver chooses concrete operational guidance while semantic capabilities remain the stable protocol.

## Default Model

Treat the project as one deployable unit unless current project-native configuration proves independent deployment targets or lifecycles. One unit may have local, test, staging, production, or custom environments.

Resolve the environment from:

1. the user's explicit environment or target;
2. the valid project-configured default;
3. one project-native default target;
4. one unambiguous previously observed target;
5. one user selection action when multiple candidates remain and no default resolves them.

Do not create a user-visible Profile setup step. Derive the internal Profile identity after observing the target.

## Controller Precedence

Select the smallest authoritative controller in this order:

1. explicit target/control method requested by the user;
2. existing project-native deployment command, workflow, or controller;
3. controller of the observed live deployment;
4. repository-hosting, container, remote-runtime, process, or proxy evidence;
5. generic fallback.

The presence of several configuration files does not mean every controller should run. Resolve conflicts through current live state and one bounded read-only observation.

## Connection Transport Precedence

Controller selection and connection transport are separate decisions. A project-native controller may remain authoritative when it internally owns transport. Otherwise, when a directly managed machine exposes or is configured for shell access, use the installed `ssh` executable and the verified SSH binding as the default transport for observation, transfer, execution, and verification. When the user authorizes local SSH credentials, resolve only the selected target's alias/configuration and let SSH try its configured agent and key files without another permission question; do not enumerate unrelated hosts or reveal key material.

A cloud provider dashboard does not make a server a repository-hosted deployment target. Browser automation—for example, a browser-driving test tool—is a last-resort control-plane adapter, not a remote-shell transport. Use it only when the exact authoritative operation has no supported project-native command, API, CLI, or SSH path. Never type deployment commands into a web terminal or upload a Release through a dashboard when an SSH binding exists or can be established. If SSH reaches a user-only authentication boundary, diagnose it and return one exact durable connection-enablement action instead of silently switching to a browser console or asking the user to execute the deployment remotely.

## Conditional Playbook Loading

- project-native controller → `playbook-project-native.md`
- repository-hosted controller → `playbook-repository-hosted.md`
- container controller → `playbook-container.md`
- direct remote/runtime/proxy controller → `playbook-remote-runtime.md`
- no specialized match → `playbook-generic-fallback.md`

Load a second playbook only when selected-command expansion exposes a material child controller that the primary playbook cannot fully establish.

## Playbook Contract

Each playbook establishes activation evidence, target observations, semantic action mapping, verification, bounded repairs, rollback/cleanup behavior, and user-only boundaries. A playbook supplies operational knowledge but cannot bypass the Capability contract, conditional Gates, or terminal verification.

Provider and tool names are non-exhaustive evidence examples. A remembered product command without matching project, target, version, authentication, effect, and verification evidence is not executable authority.
