# Direct Remote Runtime Playbook

Use this playbook when the selected environment is a directly managed remote machine or when an observed process supervisor or reverse proxy owns runtime handoff.

## Connection

Use the installed `ssh` executable as the default implementation of semantic `connect` when the target exposes shell access. This includes a cloud server, virtual machine, or directly managed host even when its provider also offers a dashboard. Derive the destination from an explicit target, project evidence, or an observed/user-supplied SSH config alias. Reuse its user, port, proxy, agent/key, and host-verification settings.

A provider dashboard or browser-accessible terminal does not outrank SSH. Do not use browser automation to type into a web shell, upload the application, execute deployment commands, or inspect ordinary runtime state when the verified SSH binding can perform the operation. Browser automation—for example, a Playwright-driven dashboard—is eligible only for an exact provider control-plane operation that has no supported project-native command, API, CLI, or SSH path.

### Authorized Local Credential Path

When the user authorizes local SSH credential use, proceed without another key-use question:

1. Resolve only the selected destination's effective configuration with the installed SSH client, such as `ssh -G <verified-destination>`; do not enumerate unrelated aliases.
2. When relevant, inspect only public agent fingerprints through `ssh-add -l`. Let SSH use the configured agent and `IdentityFile` paths; never read, copy, print, or upload private-key contents.
3. Attempt one bounded non-interactive probe through the resolved binding, equivalent to `ssh -o BatchMode=yes -o ConnectTimeout=<bounded-seconds> <verified-destination> true`. Preserve ordinary host-key checking and bounded diagnostics.
4. Continue immediately through the same binding when the probe succeeds. Do not ask the user to confirm SSH again.

Do not guess host, user, port, key path, bastion, or fingerprint, and do not bypass host-key verification. Use a project-native controller instead when the target exposes no shell or defines another authoritative path.

### Connection Failure Diagnosis

Diagnose a failed probe before returning `WAITING_USER`:

| Observed failure | Durable information or configuration needed |
|---|---|
| destination absent or name resolution failed | SSH alias or hostname/IP, login user, port, and any required proxy, bastion, VPN, or private-network route |
| timeout or no route | reachable address/network path and the cloud security-group or firewall inbound rule for the selected SSH port and trusted source |
| connection refused | correct SSH port plus an enabled/listening SSH service and non-rejecting host firewall |
| unknown or changed host key | trusted expected host-key fingerprint, or verified key-rotation evidence before updating local trust |
| no usable local identity or encrypted key unavailable | target-specific SSH `IdentityFile`/agent configuration or a locally unlocked agent identity; never request the private key or passphrase in chat |
| public-key authentication denied | correct login user and registration of the matching local public-key fingerprint in the account's authorized-key or cloud-managed SSH-key configuration, with public-key authentication enabled |
| connected user lacks project access | deploy username, project-owned remote directory, and the minimum durable file/runtime/supervisor permission or bounded privilege policy |
| target intentionally exposes no shell | the authoritative project-native API, CLI, or controller binding instead of browser-emulated shell access |

Return exactly one connection-enablement action containing only the applicable missing facts or configuration changes and the instruction to retry. Explain the observed failure safely, but do not ask the user to log into the server and run deployment commands; after access is enabled, this Skill reconnects and performs those operations itself. Do not switch to a browser console merely because SSH authentication or reachability failed.

## Build, Transfer, and Runtime

1. Observe the project-owned remote directory, current Release, live selector, runtime units, configured health, and exact residual resources without broad host inventory.
2. Prefer transfer or promotion of an immutable project artifact. If the target builds or pulls source, bind the exact source identity and inject required build-time environment before building.
3. Detect the existing runtime controller rather than installing one. Examples such as systemd, PM2, container runtimes, and equivalent supervisors are eligible only after current target evidence proves their ownership and command shape.
4. Check candidate ports and current owners before starting a parallel runtime.
5. When a reverse proxy or live selector is observed, validate its candidate configuration with the controller's native syntax check before switching. Examples such as `nginx -t` or `caddy validate` require the corresponding observed controller.
6. Verify the candidate, switch live, verify through the live path, then retire exact superseded runtime according to rollback policy.

Do not automatically install or replace global packages, users, firewalls, certificates, proxies, or supervisors. Those effects require established project ownership and the applicable Gate.

## Repair and Recovery

Bounded repairs may correct project-owned remote paths, permissions, startup parameters, build-time environment references, candidate ports, supervisor configuration, and proxy blocks. A disconnect during a possible write triggers rediscovery through the same verified destination before replay.

If post-handoff verification fails and return to the retained proven Release is safe, restore and verify old live immediately. The desired Release remains pending for diagnosis and bounded repair.
