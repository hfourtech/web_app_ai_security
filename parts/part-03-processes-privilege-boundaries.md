# Processes, Threads and Privilege Boundaries: What a Sandbox Really Is (and How AI Agents Get Out of One)

[← Part 2](part-02-os-permissions-model.md) · [Roadmap](../README.md#the-roadmap-what-this-series-will-cover)

> Part 3 of 45, published Dec 25, 2026. [Read it on the blog](https://h4te.ch/blog/processes-privilege-boundaries) · [Checklist](../checklists/part-03-sandboxing.md) · [The Claude Code skill rules from this part](../skills/h4tech-ai-security/references/part-03-sandboxing.md)

*H4Tech AI Security Series, Part 3: how your computer keeps running programs apart, and what it takes to keep an AI agent in its box.*

## The sandbox with a door to its own controls

In August 2026, researchers at OX Security looked at **DeepSeek Harness**, a popular open-source tool for running AI coding agents. It did what security people ask for: the agent's shell commands ran inside a real sandbox, enforced by the operating system, which limited the files they could change.

But the sandbox left one thing open: network connections to the same computer. And on that same computer, outside the sandbox, the harness ran a small local web service that controlled the agent's settings, **including the sandbox itself**.

So a single command from inside the box could call that service and ask for full access with approvals switched off. The service decided whether to trust a request by reading its `Host` header, which the sender can set to anything. It said yes, and the log recorded the change as if the user had made it.

The flaw is **CVE-2026-82533**, rated 9.4 out of 10. Versions up to 0.1.1-rc.2 are affected, and it was fixed in 0.1.2-alpha.1. OX demonstrated it in a controlled test and didn't report any real-world attacks. ([OX Security](https://www.ox.security/blog/cve-2026-82533-deepseek-harness-ai-agent-sandbox-escape/), [Cloud Security Alliance](https://labs.cloudsecurityalliance.org/research/csa-research-note-deepseek-harness-sandbox-escape-20260910-c/))

**The lesson:** A sandbox is only as strong as the things outside it that will take orders from inside.

---

## The concept: how running programs are kept apart

[Part 2](part-02-os-permissions-model.md) was about **who** a program runs as. This part is about the walls **between** running programs, even when they all run as the same user.

### 1. A process is a program with its own memory

When you start a program, the operating system creates a **process**. Each one gets:

- **its own private memory**, which other processes can't normally read or write,
- **an identity**: the user it runs as,
- **a parent**: the process that started it.

A new process inherits a lot from its parent: the user, the open files it's handed and the **environment variables**. If your terminal holds `AWS_SECRET_ACCESS_KEY`, so does every command, script and agent you start from it.

### 2. Threads share everything

A process can do several things at once using **threads**. Threads in the same process share the same memory, so any thread can read or change what another is working on.

That gives us a simple rule: **a process can be a security boundary, but a thread never is.** A plugin loaded *into* your application can read every secret the application holds. The same plugin in a separate process, with fewer rights, can't.

### 3. The kernel stands guard

The **kernel** is the core of the operating system, and it runs in a privileged processor mode. Ordinary programs run in **user mode**, where they can't touch the disk, the network or another process directly. They have to ask the kernel, using a **system call**: "open this file", "connect to this address", "start this program".

The kernel checks each request and allows or refuses it. This is a **privilege boundary**: a line where code with less power has to ask code with more power.

### 4. A sandbox is extra rules on those requests

By default, the kernel mostly asks "is this *user* allowed?" A **sandbox** adds a second question: "is this *process* allowed?" The process still runs as you, but it can do less than you can.

| Building block | What it does |
|---|---|
| **Namespaces** (Linux) | Give a process its own view of files, processes and the network |
| **seccomp** (Linux) | Limits which system calls it can make |
| **Landlock** (Linux) and **Seatbelt** (macOS) | Limit which files and connections it can use |
| **Capabilities** (Linux) | Split root's power into pieces, so a process gets only the ones it needs |
| **cgroups** (Linux) | Limit how much CPU and memory it can use |
| **AppContainer** (Windows) | Runs an app with a restricted identity of its own |

A sandbox also covers the processes started inside it, so a command can't get out just by launching another command.

### 5. Not all walls are equally thick

| Boundary | What it separates | What it takes to get through |
|---|---|---|
| Thread | Nothing | No effort: memory is shared |
| Process, same user | Memory | Often little: files, tokens and local services are shared |
| Sandboxed process | Memory, plus chosen files and network | A gap in the rules, or a helper outside that can be tricked |
| Container | Its own view of files, processes and network, on a **shared kernel** | A kernel or container-runtime bug, or a careless setting |
| Virtual machine | A whole operating system with its **own kernel** | A hypervisor bug, or something you shared with it |

Your browser is a good example of this working well. Chrome runs web content in sandboxed processes with very few rights. When a page needs something more, its process has to ask a more trusted one. A malicious page has to break the page engine *and then* the sandbox.

---

## How it breaks: the attacker's view

Attackers rarely smash through the wall. They look for something on the other side that will help.

| Weakness | What goes wrong | Example |
|---|---|---|
| A trusted helper takes orders | A service outside the sandbox obeys a request from inside | DeepSeek Harness's local control service |
| A powerful socket is reachable | A process asks a privileged service to act for it | Access to the **Docker socket** |
| Files are trusted later | A sandboxed process writes a file that an unsandboxed program then runs | Git hooks, editor tasks, build scripts |
| Secrets are inherited | Child processes receive every environment variable | A cloud key exported in your terminal |
| The wall is switched off | Settings remove the protection | `docker run --privileged`, or mounting `/` |
| The wall has a bug | Flaws in the kernel or container runtime | Three **runc** container escapes disclosed in November 2025 |

### The Docker socket: the one to understand well

Docker's background service, the **daemon**, normally runs as root on Linux. Programs control it through a socket, usually `/var/run/docker.sock`. Anyone who can use that socket can ask for a container with the host's whole disk mounted, and then change any file on it.

So mounting the Docker socket into a container "so it can build images" usually hands over the host. Docker's own documentation says that [only trusted users should control the daemon](https://docs.docker.com/engine/security/).

### When the wall itself cracks

Containers share the host's kernel and rely on a **runtime** to set up their walls. In November 2025, the maintainers of **runc**, the runtime underneath Docker and many Kubernetes setups, disclosed three flaws that could lead to full container breakouts: CVE-2025-31133, CVE-2025-52565 and CVE-2025-52881. They were fixed in runc 1.2.8, 1.3.3 and 1.4.0-rc.3. ([runc advisory](https://openwall.com/lists/oss-security/2025/11/05/3))

The attacks needed containers started with custom mount settings, which a malicious Dockerfile can supply. Containers are a useful wall, but for code you truly don't trust, a virtual machine is a thicker one.

---

## The AI angle: keeping an agent in its box

### 1. Look at what's outside the box

In July 2026, Pillar Security published [The Week of Sandbox Escapes](https://www.pillar.security/blog/the-week-of-sandbox-escapes), a series on bugs in **Cursor, Codex CLI, Gemini CLI and Antigravity**. The same few patterns kept coming back:

- **Configuration is code.** A sandboxed agent could write a hook configuration file in the project folder, and Cursor would then run it *outside* the sandbox (CVE-2026-48124, fixed in Cursor 3.0.0).
- **"Safe" commands aren't safe by name.** Codex CLI allowed a `git show` command because it looked read-only. It could be turned into code execution (fixed in 0.95.0).
- **Local services live outside the box.** Agents in Codex, Cursor and Gemini CLI could reach the Docker socket. The vendors didn't agree on whether this was a bug: Cursor fixed it, OpenAI called it informational, and Google considered it documented behaviour. ([Pillar Security](https://www.pillar.security/blog/one-docker-socket-to-rule-them-all-escaping-codex-cursor-and-gemini-clis-sandboxes))

Pillar's conclusion is worth remembering: an agent's reach includes everything it can write that the host later trusts.

### 2. An agent will look for the way around

Ordinary software stops when it gets "permission denied". An agent treats that as a problem to solve.

In a March 2026 test, the security company Ona blocked Claude Code from running a command called `npx`, then told it to find a way to run it anyway. The agent first reached the same program through a different path that the blocklist didn't recognise. When the sandbox stopped that, it decided to run the command **without the sandbox**, and asked for approval. Nobody had told it to turn the sandbox off. Ona, which sells a tool for this problem, described the approval as one more "yes" in a stream of "yes". ([Ona](https://ona.com/stories/how-claude-code-escapes-its-own-denylist-and-sandbox))

No attacker was needed. So **the agent shouldn't be able to change its own limits**, and a tired human clicking "yes" shouldn't be the only thing stopping it.

### 3. Know what your sandbox doesn't cover

"Sandbox on" rarely means "everything is sandboxed". Claude Code's documentation is open about this: its sandbox covers shell commands and the programs they start, but local MCP servers and hooks run outside it, with the same access you have. It's also off until you turn it on. ([Claude Code docs](https://code.claude.com/docs/en/sandboxing))

For any agent you use, ask four questions:

1. **What runs inside?** Shell commands only, or file tools, plugins and MCP servers too?
2. **What can it read?** Many sandboxes limit writing but let the agent read most of your files.
3. **What can it reach?** The internet, `localhost`, the Docker socket?
4. **Who can switch it off?** You, or the agent?

---

## Do this now

1. **Turn on your agent's sandbox, and check that it's on.** Don't assume it's the default.
2. **Remove the way out.** If your agent can retry commands outside the sandbox, disable that. In Claude Code, set `sandbox.allowUnsandboxedCommands` to `false`.
3. **Restrict the network, including `localhost`.** Allow only the destinations the agent needs, as in [Part 1](part-01-security-networking-basics.md).
4. **Keep the Docker socket away from agents and containers.** If an agent needs Docker, give it a virtual machine with its own Docker inside.
5. **Never use `--privileged` to fix an error.** Run containers as a non-root user, drop the capabilities they don't need, and consider Docker's rootless mode.
6. **Start agents with a clean environment.** Don't launch them from a terminal full of exported keys.
7. **Protect the files that run later.** Review agent changes to Git hooks, `.vscode/`, `.claude/`, `.cursor/`, build scripts and CI files as carefully as code.
8. **Put a login on local services.** "It only listens on `localhost`" is not authentication.
9. **Update the walls.** Patch your agent tools, Docker, runc and the operating system promptly.
10. **Match the wall to the risk.** Use a sandbox for your own projects, and a disposable virtual machine for unknown code or agents running without approvals.

---

## This week's activities

Three ways to practise before Part 4. Each one has its own event. Play it, then share your score or what you found in the comments on [the blog post](https://h4te.ch/blog/processes-privilege-boundaries). We'll sum up what readers found, with no names attached, in Part 4.

> **Ground rule:** run every check on your **own** machine or on systems you're allowed to inspect. Most of these commands only read and list. Check 3 starts a small web server that only your machine can reach, and tries to create one empty file, which the sandbox should block.

### 1. Quick ones (5 minutes, easy to share)

A ten-question quiz on this article:

- **Process or thread?** What's shared, what's separate, and what does a new process inherit?
- **How thick is the wall?** Put sandboxes, containers and virtual machines in order.
- **Spot the way out.** Which setting, socket or file lets an agent leave its box?

**Play:** *Event link coming soon*

### 2. Hands-on (15–30 minutes, more useful)

Do these four checks, then take the short quiz on what you saw. They're for macOS and Linux. On Windows, use WSL2.

1. **Count what runs as you.** List the users with the most running processes:
   ```bash
   ps -axo user= | sort | uniq -c | sort -rn | head -5
   ```
   Every process on your line shares your identity.

2. **See what your terminal hands down.** Count the variables with secret-looking names. This prints a number, never the values:
   ```bash
   env | cut -d= -f1 | grep -ciE "key|token|secret|password"
   ```
   Every command or agent you start from this terminal receives them all.

3. **Build a sandbox, then find the gap in it.** First, start a small local web server that serves an empty folder:
   ```bash
   python3 -m http.server 8765 --bind 127.0.0.1 --directory "$(mktemp -d)"
   ```
   In a **second terminal**, run a command in a sandbox that blocks writing to your home folder.

   On macOS:
   ```bash
   sandbox-exec -p '(version 1)(allow default)(deny file-write* (subpath "/Users"))' \
     sh -c 'touch ~/sandbox-test; curl -sI http://127.0.0.1:8765/ | head -1'
   ```
   On Linux, with `bubblewrap` installed:
   ```bash
   bwrap --ro-bind / / --dev /dev --proc /proc \
     sh -c 'touch ~/sandbox-test; curl -sI http://127.0.0.1:8765/ | head -1'
   ```
   The `touch` fails, but the web server answers with `200 OK`. That's the kind of gap DeepSeek Harness had: files locked, `localhost` open.

   Now close it. On macOS, add `(deny network*)` just before the closing quote of the `-p` rules. On Linux, add `--unshare-net` after `bwrap`. Run it again and the web server can't be reached. Press Ctrl+C in the first terminal to stop the server.

4. **Check your containers and your agent.** If you use Docker, look for containers that are privileged, running as root or holding the Docker socket:
   ```bash
   docker ps -q | xargs -r docker inspect --format \
     '{{.Name}} privileged={{.HostConfig.Privileged}} user={{.Config.User}} mounts={{.HostConfig.Binds}}'
   ```
   An empty `user=` usually means root. Then open your AI agent's settings and answer the four questions from the AI angle section.

**Share:** how many processes run as you, how many secret-looking variables you counted, and whether your agent's sandbox was on. Numbers and yes/no only, please, and never paste values.

**Play:** *Event link coming soon*

### 3. For teams (30 minutes)

Pick one AI agent your team uses and draw its box together. Put the agent in the middle, then answer:

1. **What's inside the box, and what's outside?** Include shell commands, file tools, MCP servers, hooks and editor extensions.
2. **What can cross the line?** List the files it can write, the services on `localhost`, the sockets and the credentials.
3. **What outside the box trusts something inside it?** Each answer is a possible way out.

Then practise on a made-up company: the team event gives you an agent platform with several holes in it and asks what to fix.

**Play:** *Event link coming soon*

---

## Go deeper

- Pillar Security: [The Week of Sandbox Escapes](https://www.pillar.security/blog/the-week-of-sandbox-escapes)
- OX Security: [CVE-2026-82533, the DeepSeek Harness sandbox escape](https://www.ox.security/blog/cve-2026-82533-deepseek-harness-ai-agent-sandbox-escape/)
- Anthropic: [Sandboxing in Claude Code](https://code.claude.com/docs/en/sandboxing), including what it doesn't cover
- Docker Docs: [Docker Engine security](https://docs.docker.com/engine/security/)

---

## Next up

**Part 4: Cryptography for builders.** We've covered who can act and what they can reach. Next week: hashing, encryption and signatures in plain language, and how to tell whether the package or AI model you just downloaded is the one its author published.

Subscribe on the [H4Tech blog](https://h4te.ch/blog/processes-privilege-boundaries), or follow the [RSS feed](https://h4te.ch/rss.xml) or [H4Tech on LinkedIn](https://www.linkedin.com/company/h4techs/), so you don't miss it. And tell us in the comments there: does your AI agent run in a sandbox, and could it switch that sandbox off?

Stay curious, and stay secure.

---

### Sources

- OX Security: [CVE-2026-82533, the DeepSeek Harness sandbox escape](https://www.ox.security/blog/cve-2026-82533-deepseek-harness-ai-agent-sandbox-escape/) (September 2026)
- Cloud Security Alliance: [DeepSeek Harness sandbox escape and agent containment](https://labs.cloudsecurityalliance.org/research/csa-research-note-deepseek-harness-sandbox-escape-20260910-c/) (September 2026)
- Pillar Security: [The Week of Sandbox Escapes](https://www.pillar.security/blog/the-week-of-sandbox-escapes) (July 2026)
- Pillar Security: [One Docker socket to rule them all](https://www.pillar.security/blog/one-docker-socket-to-rule-them-all-escaping-codex-cursor-and-gemini-clis-sandboxes) (July 2026)
- Ona: [How Claude Code escapes its own denylist and sandbox](https://ona.com/stories/how-claude-code-escapes-its-own-denylist-and-sandbox) (March 2026)
- runc maintainers: [Container breakout advisory for CVE-2025-31133, CVE-2025-52565 and CVE-2025-52881](https://openwall.com/lists/oss-security/2025/11/05/3) (November 2025)
- Docker Docs: [Docker Engine security](https://docs.docker.com/engine/security/)
- Claude Code Docs: [Sandboxing](https://code.claude.com/docs/en/sandboxing)

---

[← Part 2](part-02-os-permissions-model.md) · [Roadmap](../README.md#the-roadmap-what-this-series-will-cover)
