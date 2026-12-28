# BOX: process and sandbox rules

From [Part 3: Processes, Threads and Privilege Boundaries](https://h4te.ch/blog/processes-privilege-boundaries).

The idea behind all of these: a sandbox is only as strong as the things outside it that take orders from inside.

## Start with four questions about any agent

1. **What runs inside the sandbox?** Shell commands only, or file tools, plugins, hooks and MCP servers too?
2. **What can it read?** Many sandboxes limit writing but allow most reading.
3. **What can it reach?** The internet, `localhost`, the Docker socket?
4. **Who can switch it off?** The user, or the agent?

## BOX-1: Keep the Docker socket away from agents and containers

Control of `/var/run/docker.sock` usually means control of the host.

- **Look for:** `docker.sock` in Compose files, dev container settings, Kubernetes `hostPath` volumes and CI configuration.
- **Fix:** remove the mount. To build images, use a rootless builder. If an agent needs Docker, give it a virtual machine with its own Docker inside.

## BOX-2: Don't switch the container's walls off

- **Look for:** `--privileged` or `privileged: true`, `cap_add` with `SYS_ADMIN` or `ALL`, `seccomp=unconfined`, `pid: host`, `network_mode: host`, and mounts of `/`, `/etc` or a home folder.
- **Fix:** run as a non-root user, drop all capabilities and add back only what's needed, and set `no-new-privileges`. Find out what the container needed, and grant only that.

## BOX-3: Don't let an agent change its own limits

- **Look for:** agent configuration, permission files or sandbox settings that the agent can write to, and "retry without the sandbox" options.
- **Fix:** keep those files read-only to the agent or outside its workspace, and turn the retry option off. A person clicking "yes" shouldn't be the only safeguard.

## BOX-4: Review files that something else runs later

A sandboxed process can escape by writing a file that a trusted program then runs.

- **Look for:** changes to `.git/hooks/`, `.husky/`, `.vscode/`, `.claude/`, `.cursor/`, `.mcp.json`, `package.json` scripts, `Makefile`, build scripts and CI files.
- **Fix:** review them as carefully as code, whoever or whatever wrote them. When you change one of these yourself, tell the user.

## BOX-5: Don't pass secrets to child processes

A child process receives all of its parent's environment variables.

- **Look for:** subprocess calls that run a tool, plugin or model-written command with the full environment. Not passing `env` in Python's `subprocess` or Node's `child_process` means the child gets everything.
- **Fix:** pass an explicit, minimal `env`. Start agents from a terminal without exported keys. To count secret-looking names without showing values:
  ```bash
  env | cut -d= -f1 | grep -ciE "key|token|secret|password"
  ```

## BOX-6: Put a login on local services

"It only listens on `localhost`" is not authentication. In CVE-2026-82533, a sandboxed agent switched off its own sandbox through a local service that trusted the `Host` header.

- **Look for:** local control panels, development servers and MCP servers over HTTP that have no authentication, or that decide trust from `Host`, `Origin` or the source address.
- **Fix:** require a random token for each session. Check `Host` and `Origin` as well, not instead.

## BOX-7: Run untrusted code in its own process, with fewer rights

Threads share all memory, so a plugin loaded into an application can read every secret it holds.

- **Look for:** plugins, user code or model-written code run through `import`, `eval`, `exec` or Node's `vm` module, which isn't a security boundary.
- **Fix:** use a separate, sandboxed process with a minimal environment. For code nobody has vetted, use a virtual machine.

## BOX-8: Don't trust a command by its name

A read-only-looking `git show` was turned into code execution in Codex CLI.

- **Look for:** allowlists that match a command's name or prefix, and denylists meant to stop a determined program.
- **Fix:** let the sandbox enforce the limit, and treat name matching as a convenience. Never build a shell string from input: pass arguments as a list.

## BOX-9: Keep the walls patched

- **Look for:** old Docker, runc or agent tool versions. The three runc escapes disclosed in November 2025 are fixed in 1.2.8, 1.3.3 and 1.4.0-rc.3. Linux distributions may ship the fix under an older version number, so check their advisory too.
- **Fix:** update, and rebuild pinned images.

## BOX-10: Match the wall to the risk

| Code being run | Use at least |
|---|---|
| Your own project, with approvals on | The agent's sandbox |
| An agent running without approvals | A disposable virtual machine, or a container with no host access and no credentials |
| Unknown or hostile code | A disposable virtual machine |
