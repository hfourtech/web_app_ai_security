# H4 Tech AI Security Series

Web, app and AI security from the basics, one topic a week, for people who build with AI agents. **Read the articles and join the weekly activities on the [H4 Tech blog](https://h4te.ch/series/ai-security).** This repo holds what you can use alongside them:

| Where | What you'll find |
|---|---|
| [`skills/h4tech-ai-security/`](skills/h4tech-ai-security/SKILL.md) | A [Claude Code](https://code.claude.com/docs/en/overview) skill that turns the series' advice into checks for your own projects |
| [`checklists/`](checklists/) | One page of actions for each part |
| [`examples/`](examples/README.md) | Tiny, deliberately vulnerable samples, each with its fix and a test |
| [Roadmap](#roadmap) | All 45 parts, with release dates |
| [`CHANGELOG.md`](CHANGELOG.md) | What's new each week |

## Why this series

AI agents now read our email, review our code, run our pipelines and hold real credentials, and attackers use them too. Most of this year's AI incidents combined an old weakness, such as missing authentication or too many privileges, with an agent that reads untrusted input and can act on it. So the series starts with the fundamentals and builds up to agents. You don't need a security background.

New here? Start with [Part 0: The AI Security Wake-Up Call](https://h4te.ch/blog/ai-security-wake-up-call).

## Published so far

| Part | Article and activities | Checklist | Cheat sheet | Example |
|---|---|---|---|---|
| 0 | [The AI Security Wake-Up Call](https://h4te.ch/blog/ai-security-wake-up-call) | [Getting started](checklists/part-00-getting-started.md) | – | – |
| 1 | [Networking: DNS, TCP/UDP, TLS and HTTP](https://h4te.ch/blog/security-networking-basics) | [Networking](checklists/part-01-networking.md) | [PDF](https://h4te.ch/cheat-sheets/security-networking-basics.pdf) | [SSRF](examples/part-01-ssrf/) |
| 2 | [Users, files and permissions](https://h4te.ch/blog/os-permissions-model) | [Permissions](checklists/part-02-permissions.md) | [PDF](https://h4te.ch/cheat-sheets/os-permissions-model.pdf) | [File modes](examples/part-02-file-modes/) |
| 3 | [Processes, threads and privilege boundaries](https://h4te.ch/blog/processes-privilege-boundaries) | [Sandboxing](checklists/part-03-sandboxing.md) | [PDF](https://h4te.ch/cheat-sheets/processes-privilege-boundaries.pdf) | [Inherited secrets](examples/part-03-child-env/) |

A new part comes out every Friday. Follow the [RSS feed](https://h4te.ch/rss.xml) or [H4 Tech on LinkedIn](https://www.linkedin.com/company/h4techs/) to hear about it.

## Use the skill in Claude Code

Read [the skill](skills/h4tech-ai-security/) before you install it, as you should with any plugin or skill. It contains only text files, with no scripts, and it doesn't pre-approve any tools.

In a Claude Code session, run these one at a time:

```text
/plugin marketplace add hfourtech/web_app_ai_security
/plugin install ai-security@h4tech
```

New rules arrive as parts are published. To get them, run these in your terminal, then start a new session:

```bash
claude plugin marketplace update h4tech
claude plugin update ai-security@h4tech
```

<details>
<summary>Install without the plugin</summary>

From the root of your clone of this repo, link the skill into your personal skills folder. `git pull` then brings in new rules.

```bash
mkdir -p ~/.claude/skills
ln -s "$PWD/skills/h4tech-ai-security" ~/.claude/skills/h4tech-ai-security
```

To share it with a team, or to pin a version, copy the folder into your project's `.claude/skills/` instead.

</details>

Then, in any project:

- **Ask for a check:** `/h4tech-ai-security`, or `/h4tech-ai-security src/api` for one folder.
- **Or just work.** Claude can also load the skill by itself when a task touches something it covers, such as fetching URLs, container settings or agent permissions.

**What it can't do:** a skill is advice that Claude reads, not a barrier. It covers only the parts published so far, and a clean report doesn't mean a project is secure. For limits that hold, use a container or virtual machine, as [Part 3](https://h4te.ch/blog/processes-privilege-boundaries) explains.

## Roadmap

45 topics across six tracks, in order, so each part builds on the last. Dates for unpublished parts are what we expect.

### Track 1: Core security and systems fundamentals

*Every agent runs on these foundations, and trust boundaries are where prompt injection lives.*

| Part | Topic | Status |
|---|---|---|
| 1 | [Networking basics (TCP, UDP, HTTP, TLS, DNS)](https://h4te.ch/blog/security-networking-basics) | Published Dec 11, 2026 |
| 2 | [Operating system internals and the permissions model](https://h4te.ch/blog/os-permissions-model) | Published Dec 18, 2026 |
| 3 | [Processes, threads and privilege boundaries](https://h4te.ch/blog/processes-privilege-boundaries) | Published Dec 25, 2026 |
| 4 | Cryptography basics (hashing, symmetric, asymmetric, signatures) | Expected Jan 1, 2027 |
| 5 | Threat modeling and trust boundaries | Expected Jan 8, 2027 |
| 6 | Secure design principles (least privilege, defense in depth) | Expected Jan 15, 2027 |
| 7 | Core security models (CIA triad, STRIDE, kill-chain thinking) | Expected Jan 22, 2027 |

### Track 2: Web and API security

*AI agents are API clients, and AI-driven intrusions still start with web vulnerabilities.*

| Part | Topic | Status |
|---|---|---|
| 8 | OWASP-style web risks (XSS, SQL injection, CSRF, SSRF, IDOR) | Expected Jan 29, 2027 |
| 9 | Input validation and output encoding for user data | Expected Feb 5, 2027 |
| 10 | Session management, cookies and secure cookie flags | Expected Feb 12, 2027 |
| 11 | API authentication patterns (API keys, OAuth2, JWT) | Expected Feb 19, 2027 |
| 12 | Broken access control and object-level authorization | Expected Feb 26, 2027 |
| 13 | Rate limiting, quotas and abuse prevention on endpoints | Expected Mar 5, 2027 |
| 14 | File upload handling and deserialization risks | Expected Mar 12, 2027 |

### Track 3: Identity, access and secrets

*An agent is a new kind of identity acting on someone's behalf. Most AI incidents this year came down to agents holding more access than they needed.*

| Part | Topic | Status |
|---|---|---|
| 15 | Authentication factors and strong MFA design | Expected Mar 19, 2027 |
| 16 | Password storage, credential hygiene and credential stuffing | Expected Mar 26, 2027 |
| 17 | Single sign-on concepts and common SSO flows | Expected Apr 2, 2027 |
| 18 | Role-based and attribute-based access control models | Expected Apr 9, 2027 |
| 19 | Service accounts, workload identity and machine-to-machine auth | Expected Apr 16, 2027 |
| 20 | Least privilege, just-in-time and time-bound access patterns | Expected Apr 23, 2027 |
| 21 | Secrets management, vaults and key-rotation strategies | Expected Apr 30, 2027 |
| 22 | Delegation, impersonation and session-hijacking risks | Expected May 7, 2027 |

### Track 4: Cloud and infrastructure security

*AI workloads run in the cloud, and a cloud identity can be taken over in minutes.*

| Part | Topic | Status |
|---|---|---|
| 23 | Network segmentation, VPC design and private connectivity | Expected May 14, 2027 |
| 24 | Security groups, firewalls and basic WAF protections | Expected May 21, 2027 |
| 25 | Storage security for buckets, blobs and shared file systems | Expected May 28, 2027 |
| 26 | Container security and basic Kubernetes security (namespaces, RBAC) | Expected Jun 4, 2027 |
| 27 | Infrastructure as code and policy as code for security controls | Expected Jun 11, 2027 |
| 28 | Vulnerability management, patching cycles and risk-based prioritization | Expected Jun 18, 2027 |
| 29 | Endpoint hardening and basic EDR-style protection concepts | Expected Jun 25, 2027 |
| 30 | Secure configuration baselines for operating systems and cloud services | Expected Jul 2, 2027 |

### Track 5: Detection, response and secure delivery

*When attacks move at machine speed, detection and response have to be automated and well rehearsed.*

| Part | Topic | Status |
|---|---|---|
| 31 | Key log sources and what to look for in them | Expected Jul 9, 2027 |
| 32 | Detection engineering basics and writing useful rules | Expected Jul 16, 2027 |
| 33 | Incident response lifecycle, from detection to lessons learned | Expected Jul 23, 2027 |
| 34 | Alert triage, severity, escalation paths and ownership | Expected Jul 30, 2027 |
| 35 | Forensics basics, timelines and preserving evidence safely | Expected Aug 6, 2027 |
| 36 | Secure coding habits and security-focused code reviews | Expected Aug 13, 2027 |
| 37 | Security testing in CI pipelines (SAST, DAST, dependency scanning) | Expected Aug 20, 2027 |
| 38 | Using scripting and automation to glue tools together and reduce manual toil | Expected Aug 27, 2027 |

### Track 6: AI and agent security

*This is where all the earlier tracks come together.*

| Part | Topic | Status |
|---|---|---|
| 39 | How LLMs and AI agents work, from a security perspective | Expected Sep 3, 2027 |
| 40 | Prompt injection, direct and indirect, and the "lethal trifecta" | Expected Sep 10, 2027 |
| 41 | Agent permissions, tool use and human-in-the-loop controls | Expected Sep 17, 2027 |
| 42 | MCP and agent integrations: authentication, scoping and exposure | Expected Sep 24, 2027 |
| 43 | AI supply chain: models, plugins, skills and packages | Expected Oct 1, 2027 |
| 44 | Securing AI in CI/CD and developer workflows | Expected Oct 8, 2027 |
| 45 | Data leakage, privacy and governance for AI systems | Expected Oct 15, 2027 |

## Contribute

Found a rule that's wrong, or have one to suggest? See [CONTRIBUTING.md](CONTRIBUTING.md). If a rule could put someone at risk, report it privately: see [SECURITY.md](SECURITY.md).

## Licence

- **The skill and the examples** are under the MIT License ([skill](skills/h4tech-ai-security/LICENSE), [examples](examples/LICENSE)). You can use, change and share them.
- **Everything else**, including the checklists, is © 2026 H4 Tech Solutions Private Limited, all rights reserved. You're welcome to paste the checklists into your own issues and internal documents.
