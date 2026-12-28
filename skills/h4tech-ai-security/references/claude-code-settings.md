# Hardening Claude Code

Supports NET-3, NET-4, PERM-6 and BOX-3. Checked against the Claude Code documentation on 2026-12-27. Settings change, so confirm them in the [settings reference](https://code.claude.com/docs/en/settings-reference) before relying on them. Some need a recent version, so check `claude --version` and update first.

**Propose these changes and let the user make them.** An agent shouldn't edit its own limits.

## A starting point

For `~/.claude/settings.json`. Merge it with what's already there.

```json
{
  "permissions": {
    "disableBypassPermissionsMode": "disable",
    "deny": [
      "Read(~/.ssh/**)",
      "Read(~/.aws/**)",
      "Read(~/.kube/**)",
      "Read(~/.npmrc)",
      "Read(./.env)",
      "Read(./.env.local)"
    ],
    "ask": [
      "Bash(curl *)",
      "Bash(wget *)",
      "Bash(ping *)",
      "Bash(nslookup *)",
      "Bash(dig *)",
      "Bash(ssh *)",
      "Bash(git push *)"
    ]
  },
  "sandbox": {
    "enabled": true,
    "failIfUnavailable": true,
    "allowUnsandboxedCommands": false,
    "credentials": {
      "files": [
        { "path": "~/.npmrc", "mode": "deny" },
        { "path": "~/.kube", "mode": "deny" }
      ],
      "envVars": [{ "name": "GITHUB_TOKEN", "mode": "deny" }]
    }
  }
}
```

| Setting | Effect |
|---|---|
| `disableBypassPermissionsMode` | Makes Claude Code ignore `--dangerously-skip-permissions` |
| `deny` with `Read(...)` | Stops the file tools from opening those paths |
| `ask` | Prompts even when a narrower allow rule matches |
| `sandbox.enabled` | Turns on the Bash sandbox, which is off by default |
| `failIfUnavailable` | Refuses to start if the sandbox can't, instead of running without it |
| `allowUnsandboxedCommands: false` | Stops Claude from retrying a blocked command outside the sandbox |
| `sandbox.credentials` | Hides these files and variables from sandboxed commands |

**Tell the user what may break:** npm with private packages, `kubectl`, and GitHub tools that use `GITHUB_TOKEN` can stop working inside the sandbox. Remove the entries they need. On native Windows the sandbox isn't supported, so `failIfUnavailable` would stop Claude Code from starting. Use WSL2 there.

## What this doesn't cover

- **The sandbox isn't a security boundary.** The [documentation](https://code.claude.com/docs/en/sandboxing) says so: it catches mistakes, but someone who can choose the commands Claude runs, for example through a malicious repository, can get around it. For untrusted code, run all of Claude Code in a container or virtual machine.
- **The sandbox covers shell commands only.** Built-in file tools follow the permission rules instead. Hooks and local MCP servers run outside it, with the user's full access.
- **Bash rules match text.** `Bash(curl *)` doesn't match `/usr/bin/curl` or `sh -c 'curl ...'`.
- **Network access follows the permission mode by default.** To refuse every host that isn't listed, set `sandbox.network.allowedDomains` and `sandbox.network.strictAllowlist: true`.
