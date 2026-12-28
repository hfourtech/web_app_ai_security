# Checklist: processes and sandboxes

From [Part 3: Processes, Threads and Privilege Boundaries](https://h4te.ch/blog/processes-privilege-boundaries#do-this-now). To track progress, paste this list into a GitHub issue, where the boxes can be ticked.

**The agent's sandbox**

- [ ] **It's on, and you've checked.**
  *Check:* ask the agent to create a file in your home folder with a shell command. It should be blocked.
- [ ] **The agent can't step outside it.** In Claude Code, `sandbox.allowUnsandboxedCommands` is `false`.
- [ ] **Its network access is limited, including `localhost`.**
- [ ] **It starts with a clean environment.**
  *Check:* in the terminal you start it from, you can explain every variable this counts. It never shows values:
  ```bash
  env | cut -d= -f1 | grep -ciE "key|token|secret|password"
  ```

**Containers**

- [ ] **No agent or container can reach the Docker socket.** An agent that needs Docker has a virtual machine with its own.
- [ ] **Nothing runs with `--privileged`**, containers run as a non-root user, and capabilities they don't need are dropped.
  *Check:* look for `privileged=true`, an empty `user=` (usually root) and `docker.sock`:
  ```bash
  docker ps -q | xargs -r docker inspect --format \
    '{{.Name}} privileged={{.HostConfig.Privileged}} user={{.Config.User}} mounts={{.HostConfig.Binds}}'
  ```

**Around the sandbox**

- [ ] **Agent changes to files that run later are reviewed like code:** Git hooks, `.vscode/`, `.claude/`, `.cursor/`, build scripts and CI files.
- [ ] **Local services need a login**, even if they only listen on `localhost`.
- [ ] **Agent tools, Docker, runc and the operating system are up to date.**
- [ ] **The wall matches the risk:** a sandbox for your own projects, and a disposable virtual machine for unknown code or agents running without approvals.
