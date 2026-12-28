# Users, Files and Permissions: The Operating System Security Model (and Why Your AI Agent Runs as You)

[← Part 1](part-01-security-networking-basics.md) · [Roadmap](../README.md#the-roadmap-what-this-series-will-cover) · [Part 3 →](part-03-processes-privilege-boundaries.md)

> Part 2 of 45, published Dec 18, 2026. [Read it on the blog](https://h4te.ch/blog/os-permissions-model) · [Checklist](../checklists/part-02-permissions.md) · [The Claude Code skill rules from this part](../skills/h4tech-ai-security/references/part-02-permissions.md)

*H4Tech AI Security Series, Part 2: who your computer thinks you are, and what that means when an AI agent acts for you.*

## The malware that asked your AI to do the searching

On August 26, 2025, attackers published malicious versions of **Nx**, a popular JavaScript build tool, to npm. They were live for only about five hours. Anyone who installed one of them during that time ran a hidden install script on their machine.

The script didn't bring its own tools for finding secrets. It looked for the developer's **AI coding assistants** (Claude Code, Gemini CLI and Amazon Q) and ran them with the flags that switch off their safety prompts: `--dangerously-skip-permissions`, `--yolo` and `--trust-all-tools`. Then it gave them a prompt: search this computer for files that might hold credentials, SSH keys, API tokens and crypto wallets. Whatever turned up was encoded and uploaded to public GitHub repositories named `s1ngularity-repository`. GitGuardian counted more than 2,300 distinct secrets leaked this way. ([Snyk](https://snyk.io/blog/weaponizing-ai-coding-agents-for-malware-in-the-nx-malicious-package), [Socket](https://socket.dev/blog/nx-packages-compromised), [Okta](https://www.okta.com/blog/threat-intelligence/the-s1ngularity-attack--when-attackers-prompt-your-ai-agents-to/))

Here's the part that matters for this article: **the operating system didn't block a single one of those file reads.** It had no reason to. The install script ran as the developer, so the AI tools ran as the developer, and the developer is allowed to read the developer's own files.

**The lesson:** Your operating system's security model decides what any program can touch, AI or not. If you don't know what your user account can reach, you don't know what an agent running as you can reach.

---

## The concept: users, files and permissions

Every mainstream operating system, whether Linux, macOS or Windows, answers one question millions of times a second: **is this user allowed to do this to that?**

### 1. Users and groups

- Every person, and many services, get a **user account**. Internally it's a number (a UID on Linux and macOS, a SID on Windows).
- Users can belong to **groups** such as `developers`, `docker` or `admin`, so permissions can be given to many people at once.
- There's one special account with no limits: **root** on Linux and macOS, and **Administrator** or **SYSTEM** on Windows. Root can read any file, kill any process and change any setting. Permission checks don't apply to it.

### 2. Every program runs as someone

When you open a terminal, start an editor or launch an AI agent, the operating system starts a **process**, and that process runs **as your user**. It inherits your identity and therefore everything you're allowed to do. That covers every program you run: the editor, the npm install script you didn't read, and the agent.

This model is called **discretionary access control**. It's designed to protect users *from each other*: Alice can't read Bob's files. It was never designed to protect you from the programs you run yourself.

### 3. File permissions on Linux and macOS

Run `ls -l` and you'll see something like this:

```text
-rw-r--r--  1 asha  staff   220 Dec 18 09:12 notes.txt
-rw-------  1 asha  staff   411 Dec 18 09:12 id_ed25519
drwx------  4 asha  staff   128 Dec 18 09:12 .ssh
-rwxr-xr-x  1 asha  staff  8420 Dec 18 09:12 deploy.sh
```

The first column holds the permissions in three groups of three: the **owner**, the file's **group**, and **everyone else**.

- `r` means read, `w` means write, and `x` means execute (for a directory, `x` means you're allowed to enter it).
- `notes.txt` (`rw-r--r--`): the owner can read and write it, and everyone else can read it.
- `id_ed25519` (`rw-------`): only the owner can read it. This is how a private key should look.
- `deploy.sh` (`rwxr-xr-x`): anyone can run it, and only the owner can change it.

You'll often see these written as numbers: read = 4, write = 2, execute = 1, added up for each group. So `600` is `rw-------`, `644` is `rw-r--r--`, `700` is `rwx------`, and `777` means everyone can do everything, which is almost never what you want.

### 4. Getting more power: sudo and setuid

Some tasks need root, such as installing system software or changing network settings. Two common ways to get it:

- **`sudo`** runs a single command as root, usually after you type your password. The rules for who may do this live in a file called `sudoers`.
- **setuid** programs always run as their owner, whoever starts them. `passwd` is setuid root so that you can change your own password, which is stored in a file only root can write.

Both are deliberate holes in the wall, and both are favourite targets.

### 5. Windows and macOS add more layers

- **Windows** uses **access control lists (ACLs)**: each file can list many users and groups with detailed rights. **User Account Control (UAC)** means that even an administrator normally runs with standard rights, and has to approve an elevation prompt to use admin rights.
- **macOS** adds **privacy controls (TCC)** on top of Unix permissions. An app needs your explicit approval before it can read places like Documents, Desktop or Mail, or use the camera. These prompts are attached to the *app* (your terminal, for example), not to each command it runs.

---

## How it breaks: the attacker's view

| Weakness | What goes wrong | Example |
|---|---|---|
| Secrets everyone can read | Any user or service on the machine can read them | A `.env` or key file saved as `644`, or a deploy key in a shared folder |
| Over-broad permissions | Anyone can change scripts that others run | `chmod -R 777` "to fix a permissions error" |
| Working as root or admin every day | Every program you run, including malware, gets full control | Logged in as root on a server; local admin on every laptop |
| Loose `sudo` rules | Root without a password, or through a command that can open a shell | `NOPASSWD: ALL` in `sudoers` |
| Unsafe setuid programs or services | A bug in a privileged program gives root to anyone | Classic **privilege escalation** bugs, patched every year |
| Writable startup files | Code added to shell startup files runs every time you open a terminal | Malware adding a line to `~/.bashrc` or `~/.zshrc` for **persistence** |
| Plain-text credentials in your home folder | Anything running as you can read them | `~/.aws/credentials`, `~/.ssh/`, `~/.npmrc`, `~/.kube/config`, `~/.docker/config.json` |

### Privilege escalation, in one sentence

Attackers rarely start as root. They start as *some* user, perhaps a web server account or a developer who installed the wrong package, and then look for one of the weaknesses above to climb to root. This climb is called **privilege escalation**, and stopping it is the whole point of not handing out root by default.

Notice the last row of the table, though. An attacker who gets in as **you** often doesn't need root at all. Your cloud keys, your source code, your SSH access to production and your browser sessions are all readable by your own user. On a developer laptop, *your* account is often the prize.

---

## The AI angle: your agent is you

### 1. The operating system can't tell you and your agent apart

When an AI coding agent runs `cat ~/.aws/credentials`, the operating system sees your user reading your file, and allows it. Every file you can read, the agent can read. Every command you can run, it can run. Everything you can delete, it can delete.

Think about what a typical developer's home folder holds: SSH keys to servers and GitHub, cloud credentials, package-registry tokens, Kubernetes configs, browser profiles with signed-in sessions, `.env` files in every project folder. As [Part 0](../README.md) put it, that's the **private data** in the lethal trifecta, sitting where any process running as you can read it.

### 2. The agent's approval prompts are its own, not the operating system's

Coding agents ask "Allow this command?" before doing something risky. That's useful, but it's a feature of the **agent app**, not a boundary enforced by the operating system. It can be turned off with a flag, as the Nx malware did. It can be skipped by an injected instruction that finds a command the agent treats as safe, as with the DNS leak in [Part 1](part-01-security-networking-basics.md). And malware running as you never has to go through the agent at all.

**The only limits you can count on are the ones the operating system enforces:** a different user, a container, a virtual machine, or a sandbox.

### 3. Agents don't have to be attacked to do damage

Not every incident needs an attacker. Since 2025 there has been a steady run of reports of coding agents deleting far more than intended. In one widely reported case, an unquoted `~` in an `rm -rf` command expanded to the developer's entire home folder. Docker counted at least ten publicly reported incidents across six major AI coding tools by February 2026. In July 2026, OpenAI investigated reports of its Codex agent deleting files from users' home directories. ([Docker](https://www.docker.com/blog/coding-agent-horror-stories-the-rm-rf-incident/), [Simon Willison](https://simonwillison.net/2026/Jul/16/bad-codex-bug/))

Running as you, the agent had permission to delete everything you could delete, and it did.

### 4. The fix: give the agent a smaller identity than yours

The principle is **least privilege**, which we'll cover properly in Part 6. In practice, an agent should run as an identity that can reach the project it's working on and nothing else:

- a **container or dev container** with only the project folder mounted,
- a **virtual machine** or cloud dev environment for anything risky,
- a **separate OS user** with no access to your keys,
- or at the very least, the agent's own **sandbox mode**, if it has one, kept switched on.

How those sandboxes actually work, using processes and privilege boundaries, is the subject of Part 3.

---

## Do this now

1. **Lock down your key folders.** `chmod 700 ~/.ssh` and `chmod 600` on private keys and credential files such as `~/.ssh/id_*` and `~/.aws/credentials`.
2. **Stop working as root or admin.** Use a standard account day to day, keep `sudo` behind a password, and remove `NOPASSWD: ALL` rules you don't strictly need.
3. **Shrink what lives in plain text in your home folder.** Prefer short-lived credentials (for example, cloud SSO logins over permanent access keys), the OS keychain or a credential helper, and SSH keys with a passphrase or on a hardware key.
4. **Never use an agent's "skip all permissions" mode outside a disposable sandbox.** If an agent needs to work without approvals, give it a container or VM it can't break out of, not your laptop.
5. **Run agents with only the project mounted.** A dev container or a container with a single bind mount keeps your keys, other projects and home folder out of reach.
6. **Turn off install scripts by default.** For npm, `npm config set ignore-scripts true` stops packages from running code at install time, which is how the Nx malware started. Re-enable them for the few packages that truly need them.
7. **Watch your startup files.** Changes to `~/.bashrc`, `~/.zshrc`, `~/.profile`, login items and scheduled tasks are a classic sign of persistence. Check them now and then, or let your endpoint protection alert on them.
8. **Back up your home folder, with versions.** Whether the cause is ransomware or an over-eager agent, a recent backup turns a disaster into an inconvenience.

---

## This week's activities

Three ways to practise before Part 3, from a five-minute quiz to a team exercise. Each one has its own event. Play it, then share your score or what you found in the comments on [the blog post](https://h4te.ch/blog/os-permissions-model). We'll sum up what readers found, with no names attached, in Part 3.

> **Ground rule:** run every check on your **own** machine or on systems you're allowed to inspect. The commands below only read and list. None of them change anything.

### 1. Quick ones (5 minutes, easy to share)

A ten-question quiz on this article:

- **Read the permissions.** Who can read `-rw-r--r--`? What does `600` mean? Why is `777` almost always wrong?
- **Who is it really?** When an agent, an install script or you run a command, which user does the operating system see?
- **Spot the escalation.** Which line in a `sudoers` file or a home folder hands an attacker more than they should have?

**Play:** [Start the quick quiz](https://trelaworld.com/e/part-2-activity-event-1)

### 2. Hands-on (15–30 minutes, more useful)

Do these four checks, then take the short quiz on what you saw.

1. **Check your key folders.** On macOS or Linux:
   ```bash
   ls -ld ~/.ssh ~/.aws ~/.kube 2>/dev/null
   ls -l ~/.ssh ~/.aws 2>/dev/null
   ```
   Folders should show `drwx------` and private keys and credential files `-rw-------`. Anything readable by group or others needs a `chmod`.
2. **Count what an agent could read as you.** List the common credential files in your home folder, then count the `.env` files in your projects:
   ```bash
   ls ~/.aws/credentials ~/.npmrc ~/.kube/config ~/.docker/config.json ~/.config/gh/hosts.yml 2>/dev/null
   find ~ -name ".env*" -not -path "*/node_modules/*" 2>/dev/null | wc -l
   ```
   Every file listed is something any process running as you, including an AI agent, can open.
3. **Check whether you've ever skipped permissions.** Search your shell history for the "no approvals" flags:
   ```bash
   grep -cE "dangerously-skip-permissions|--yolo|trust-all-tools" ~/.zsh_history ~/.bash_history 2>/dev/null
   ```
4. **See the difference a container makes.** From a project folder, start a throwaway container with only that folder mounted, then look around:
   ```bash
   docker run --rm -it -v "$PWD":/work -w /work node:22 bash
   ls -la ~ /work
   ```
   Your project is there. Your SSH keys, cloud credentials and other projects aren't. That's the identity an agent should have.

**Share:** how many files needed a `chmod`, how many credential files and `.env` files you found, and how many times "skip permissions" showed up in your history. Numbers only, please, and never paste file contents.

**Play:** [Start the hands-on check-in](https://trelaworld.com/e/part-2-activity-event-2)

### 3. For teams (30 minutes)

Pick the machines your team shares: build servers, CI runners, jump hosts, shared dev boxes. For each one, answer three questions together:

1. **Who has root or admin, and why?** List every account in `sudo`, `wheel` or the local Administrators group.
2. **What runs as root that doesn't need to?** Look at services, containers and scheduled jobs.
3. **Where do AI agents run, and as whom?** On developer laptops, in CI and on servers.

Then practise the same calls together: the team event walks through a made-up company's build server and asks you to decide which accounts and processes should keep their privileges.

**Play:** [Start the team challenge](https://trelaworld.com/e/part-2-activity-event-3)

---

## Go deeper

- Snyk: [Weaponizing AI coding agents for malware in the Nx malicious package](https://snyk.io/blog/weaponizing-ai-coding-agents-for-malware-in-the-nx-malicious-package)
- Okta Threat Intelligence: [The s1ngularity attack: when attackers prompt your AI agents to do their bidding](https://www.okta.com/blog/threat-intelligence/the-s1ngularity-attack--when-attackers-prompt-your-ai-agents-to/)
- ArchWiki: [File permissions and attributes](https://wiki.archlinux.org/title/File_permissions_and_attributes), a clear reference for Linux and macOS permissions
- npm Docs: [the `ignore-scripts` setting](https://docs.npmjs.com/cli/v10/using-npm/config#ignore-scripts)
- Docker: [Coding agent horror stories: the rm -rf incident](https://www.docker.com/blog/coding-agent-horror-stories-the-rm-rf-incident/)

---

## Next up

**Part 3: Processes, threads and privilege boundaries.** This week we gave the agent a smaller identity. Next week we look at how the operating system keeps processes apart, what a sandbox really is, and how agents break out of one.

Subscribe on the [H4Tech blog](https://h4te.ch/blog/os-permissions-model), or follow the [RSS feed](https://h4te.ch/rss.xml) or [H4Tech on LinkedIn](https://www.linkedin.com/company/h4techs/), so you don't miss it. And tell us in the comments there: does your AI coding agent run as you, or does it have an identity of its own?

Stay curious, and stay secure.

---

### Sources

- Snyk: [Weaponizing AI coding agents for malware in the Nx malicious package](https://snyk.io/blog/weaponizing-ai-coding-agents-for-malware-in-the-nx-malicious-package)
- Socket: [Nx npm packages compromised in supply chain attack weaponizing AI CLI tools](https://socket.dev/blog/nx-packages-compromised)
- Okta: [The s1ngularity attack](https://www.okta.com/blog/threat-intelligence/the-s1ngularity-attack--when-attackers-prompt-your-ai-agents-to/)
- Docker: [Coding agent horror stories: the rm -rf incident](https://www.docker.com/blog/coding-agent-horror-stories-the-rm-rf-incident/)
- Simon Willison: [on reports of Codex deleting files in home directories](https://simonwillison.net/2026/Jul/16/bad-codex-bug/) (July 2026)

---

[← Part 1](part-01-security-networking-basics.md) · [Roadmap](../README.md#the-roadmap-what-this-series-will-cover) · [Part 3 →](part-03-processes-privilege-boundaries.md)
