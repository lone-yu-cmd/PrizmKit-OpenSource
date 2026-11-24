# Repository-Hosted Deployment Playbook

Use this playbook when an observed hosting control plane owns build, release, promotion, traffic, or runtime operations and the project contains matching native configuration or binding evidence. A cloud server or virtual machine does not match merely because its provider has a web dashboard; when the project directly owns the machine and shell access is established, use the remote-runtime playbook and SSH.

## Discovery

1. Inspect native project configuration and local project-binding metadata.
2. Verify the installed controller executable, version, supported help, current authentication identity, organization/project binding, and selected environment.
3. Observe current deployments, aliases, promotion state, and configured environment-variable names without displaying Secret values.

Tools such as Vercel, Netlify, Fly.io, and similar repository-hosted platforms are non-exhaustive examples. Commands such as `vercel deploy --prod`, `netlify deploy --prod`, or `fly deploy` may be used only when installed capability, current binding, and applicable official evidence prove the exact shape for the selected target.

## Deploy and Operate

Use the native controller to create or promote the fixed desired Release, observe an asynchronous request until terminal, then verify deployment identity, alias/live selection, configured health, and public-path behavior when required.

Use native status, bounded logs, restart/redeploy, and rollback operations when the observed controller supports them. Keep credentials in the host's Secret or environment system.

## Repair and User Boundaries

Repair project-owned hosting configuration, build settings, output paths, and environment-variable references when current evidence identifies the defect. Authentication login, MFA, unresolved account/project selection, billing boundary, and unknown shared-domain ownership remain user actions.

After success, recommend host-compatible CI/CD when no automatic repository trigger exists.
