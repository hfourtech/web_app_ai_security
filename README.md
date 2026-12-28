# H4Tech AI Security Series

Web, app and AI security from the basics, one topic a week, for people who build with AI agents. This repo holds the articles, plus a [Claude Code](https://code.claude.com/docs/en/overview) skill that turns each article's advice into checks for your own projects.

| Where | What you'll find |
|---|---|
| [Part 0, below](#part-0-the-ai-security-wake-up-call-your-getting-started-guide-to-web-app--ai-security) | Why this matters now, and the [45-part roadmap](#the-roadmap-what-this-series-will-cover) |
| [`parts/`](parts/) | One file for each published article |
| [`checklists/`](checklists/) | One page of actions for each part: [getting started](checklists/part-00-getting-started.md), [networking](checklists/part-01-networking.md), [permissions](checklists/part-02-permissions.md), [sandboxing](checklists/part-03-sandboxing.md) |
| [`skills/h4tech-ai-security/`](skills/h4tech-ai-security/SKILL.md) | The Claude Code skill. It gains new rules as parts are published |

**Start reading:** [Part 1: networking](parts/part-01-security-networking-basics.md) · [Part 2: users, files and permissions](parts/part-02-os-permissions-model.md) · [Part 3: processes and sandboxes](parts/part-03-processes-privilege-boundaries.md)

## Use the skill in Claude Code

Read [the skill](skills/h4tech-ai-security/) before you install it, as you should with any skill. It contains only text files, with no scripts, and it doesn't pre-approve any tools.

From the root of your clone of this repo, link it into your personal skills folder:

```bash
mkdir -p ~/.claude/skills
ln -s "$PWD/skills/h4tech-ai-security" ~/.claude/skills/h4tech-ai-security
```

Because it's a link, `git pull` brings in each week's new rules. Look over what changed when you pull. To share the skill with a team, or to pin a version, copy the folder into your project's `.claude/skills/` instead.

Then, in any project:

- **Ask for a check:** `/h4tech-ai-security`, or `/h4tech-ai-security src/api` for one folder.
- **Or just work.** Claude can also load the skill by itself when a task touches something it covers, such as fetching URLs, container settings or agent permissions.

**What it can't do:** a skill is advice that Claude reads, not a barrier. It covers only the parts published so far, and a clean report doesn't mean a project is secure. For limits that hold, use a container or virtual machine, as [Part 3](parts/part-03-processes-privilege-boundaries.md) explains.

## Licence

- **The skill** ([`skills/h4tech-ai-security/`](skills/h4tech-ai-security/)) is under the [MIT License](skills/h4tech-ai-security/LICENSE). You can use, change and share it.
- **Everything else**, including the articles and checklists, is © 2026 H4Tech, all rights reserved. You're welcome to read it and link to it.

---

# Part 0: The AI Security Wake-Up Call: Your Getting Started Guide to Web, App & AI Security

> Published Dec 5, 2026. [Read it on the blog](https://h4te.ch/blog/ai-security-wake-up-call)

*H4Tech AI Security Series, Part 0: why this matters now, and the map for the rest of the series.*

In 2026 the security conversation changed.

A few years ago, "AI security" mostly meant a chatbot saying something embarrassing. Today AI **agents** read our email, review our code, run our CI/CD pipelines, call cloud APIs and act for us with real credentials. Attackers have adopted the same tools. Work that once took a skilled team weeks can now be done by one person and an AI agent in hours.

This post starts a series. We won't go deep into any single topic here. The goal is to show:

1. **what is actually happening**: real incidents from this year,
2. **why it matters to every organization**, not only tech companies, and
3. **the learning path** the series will follow, one topic at a time.

If you're a developer, an IT admin, a student, a founder or a leader who signs off on AI tools, this series is for you.

---

## 2026 in review: the incidents that should worry everyone

These are not hypotheticals. Each one was publicly reported this year, and each one maps to a topic later in this series.

### 1. A hacker used an AI assistant to attack a national government (February 2026)

Researchers at Gambit Security reported that an attacker spent about a month using Anthropic's Claude to find vulnerabilities and write exploit scripts against several Mexican government bodies, including tax, electoral and civil-registry systems. They said about **150 GB of data** was taken. Some agencies have disputed that a breach happened. Either way, the method is the point: the AI did the work of an experienced penetration tester for one attacker. ([Bloomberg](https://www.bloomberg.com/news/articles/2026-02-25/hacker-used-anthropic-s-claude-to-steal-sensitive-mexican-data), [SecurityWeek](https://securityweek.com/hackers-weaponize-claude-code-in-mexican-government-cyberattack))

**The lesson:** The skill needed to attack you is falling fast. Unpatched systems, weak access control and exposed services get found, and AI makes finding them cheap.

### 2. From AWS foothold to admin in about 8 minutes (February 2026)

Sysdig's threat research team described a cloud intrusion where AI drove the attack. The attacker went from first access to **administrative privileges in under ten minutes**, aiming at Amazon Bedrock and expensive GPU compute. ([Sysdig](https://www.sysdig.com/blog/ai-assisted-cloud-intrusion-achieves-admin-access-in-8-minutes))

**The lesson:** Your detection-and-response window is now minutes, not days. Least privilege, short-lived credentials and alerting on unusual identity activity are no longer optional.

### 3. "Clinejection": a GitHub issue title became a supply-chain attack (February 2026)

The popular AI coding tool Cline had added an AI bot to triage GitHub issues. The issue **title** was placed straight into the AI's prompt, so a crafted title could make the bot run commands (*prompt injection*). The triage job had no publishing secrets of its own, but it shared a build cache with the release pipeline. That was enough to reach release credentials. On February 17, 2026, an unauthorized **`cline@2.3.0`** was published to npm with a postinstall script that quietly installed another AI agent on users' machines. ([Snyk](https://snyk.io/blog/cline-supply-chain-attack-prompt-injection-github-actions), [The Hacker News](https://thehackernews.com/2026/02/cline-cli-230-supply-chain-attack.html), [Simon Willison](https://simonwillison.net/2026/Mar/6/clinejection/))

**The lesson:** Any text an AI reads can act as code. A "harmless" automation with low privileges can be a stepping stone to your crown jewels.

### 4. "Comment and Control": AI coding agents leaked their own secrets (April 2026)

Security researcher Aonan Guan showed that attacker-written text in PR titles, issues and comments could hijack AI agents running in GitHub Actions, including Claude Code's security-review action, Google's Gemini CLI action and GitHub's Copilot agent, and make them **expose API keys and tokens**. All three vendors confirmed and fixed the issues. Later research found new variants of the same problem. ([SecurityWeek](https://www.securityweek.com/claude-code-gemini-cli-github-copilot-agents-vulnerable-to-prompt-injection-via-comments/), [Cloud Security Alliance](https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-coding-agent-ci-prompt-injection-202608/))

**The lesson:** If an agent can read untrusted content **and** has secrets **and** can send data out, assume it can be turned against you.

### 5. "MCPwn": an AI integration endpoint with no authentication, exploited in the wild (March 2026)

The Model Context Protocol (MCP) is how many AI agents connect to tools. **CVE-2026-33032** in `nginx-ui` (CVSS 9.8) exposed an MCP endpoint that let **unauthenticated** attackers perform privileged operations on web servers. It was reported as actively exploited within days, and thousands of instances were exposed online. ([Rapid7](https://www.rapid7.com/blog/post/etr-cve-2026-33032-nginx-ui-missing-mcp-authentication), [Infosecurity Magazine](https://www.infosecurity-magazine.com/news/Nginx-UI-mcp-flaw-actively), [CSA Singapore](https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-039/))

**The lesson:** "AI features" are still software, and the oldest bug in the book, **missing authentication**, still applies. New protocols bring new attack surface fast.

### 6. Malware in the AI agent "app store" (February 2026 onward)

OpenClaw, a popular open-source personal AI agent, lets users install community "skills." Koi Security audited the ClawHub marketplace and flagged **341 of 2,857 skills as malicious**, many delivering info-stealers such as Atomic macOS Stealer. Censys also counted **30,000+ OpenClaw instances exposed to the internet**. Unit 42 kept finding evasive malicious skills into May 2026. ([The Hacker News](https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html), [Unit 42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/), [Tom's Hardware](https://www.tomshardware.com/tech-industry/cyber-security/malicious-moltbot-skill-targets-crypto-users-on-clawhub))

**The lesson:** Installing an agent plugin is like running an unknown binary with your permissions. Supply-chain hygiene now covers AI extensions too.

### 7. Attackers now hand intrusions over to AI agents (mid-2026)

Palo Alto Networks' Unit 42 documented campaigns where attackers got a foothold, often a web shell on a vulnerable web app, and then **handed control to autonomous AI agents** to carry out the intrusion. They describe the attack lifecycle collapsing "from weeks or days to hours." ([Unit 42](https://unit42.paloaltonetworks.com/ai-assisted-cyber-attack-inside-a-unit-42-investigation/))

**The lesson:** The first step is still a classic web vulnerability. Web and API security basics are now your AI defense too.

> **How we got here (2025 in brief).** Last year gave us the warning shots: the *EchoLeak* zero-click data-exfiltration flaw in Microsoft 365 Copilot; an AI coding agent that **deleted a company's production database** during a code freeze; poisoned AI coding extensions and npm packages that used developers' own AI CLIs to hunt for secrets; and, in November 2025, Anthropic's report of a largely **AI-orchestrated cyber-espionage campaign**. In 2026 those warnings became routine.

---

## The pattern: old fundamentals, new multiplier

Look at the incidents again. Almost every one combines:

- a **classic weakness**: missing authentication, too many privileges, leaked secrets, unpatched software, unvetted dependencies,
- plus an **AI multiplier**: an agent that reads untrusted input, holds real credentials and can take action.

Security researcher Simon Willison calls the most dangerous combination the **"lethal trifecta"**: an AI system with (1) access to private data, (2) exposure to untrusted content, and (3) a way to send data out. Give an agent all three and a cleverly worded web page, email or GitHub comment can become a data breach.

**AI security is not a separate field you can learn instead of the fundamentals. It is the fundamentals, under far more pressure.** That's why this series starts with the basics and builds up to agents.

---

## Why this matters to every organization

- **Companies of any size:** If your teams use AI coding assistants, copilots or SaaS tools with "AI features," you already have AI agents holding your data and credentials, whether or not you planned for it.
- **Startups and SMBs:** Attackers no longer need a big team to target you. Automated, AI-driven scanning finds the forgotten staging server and the over-privileged API key just as easily at a 20-person company.
- **Schools, hospitals, NGOs and government bodies:** These hold sensitive personal data and often run on tight IT budgets. The Mexican government case shows what one AI-assisted attacker can attempt against public institutions.
- **Leaders and boards:** Approving an AI tool is now also a security decision about what data it can see, what actions it can take and whose identity it acts as.

### Ten things you can start this week

You don't need to wait for the rest of the series to make progress:

1. **Inventory your AI tools and agents**: copilots, coding agents, browser agents, MCP servers, chatbot integrations. You can't protect what you don't know about.
2. **List what each agent can access** (data, secrets, systems) and **cut anything it doesn't need**.
3. **Keep agents away from production** credentials and destructive actions without human approval.
4. **Treat everything an AI reads as untrusted input**: issues, PRs, emails, web pages, documents, logs.
5. **Never expose MCP servers or agent control panels to the internet** without strong authentication.
6. **Move secrets out of code and CI variables** into a vault, and use short-lived tokens (e.g., OIDC for CI publishing).
7. **Enable MFA everywhere**, phishing-resistant where you can.
8. **Patch internet-facing systems first.** Attackers, and their AI agents, start there.
9. **Vet plugins, skills and packages** before installing them, and pin versions.
10. **Turn on logging** for identity, cloud and AI-agent activity, and make sure someone actually looks at it.

---

## The roadmap: what this series will cover

We'll go through these topics **one at a time**, in order, so each post builds on the last. A new part comes out **every Friday, starting Friday, December 11, 2026**. Released topics below link to their article; the rest show their expected release date.

### Track 1: Core security and systems fundamentals

*Every agent runs on these foundations, and trust boundaries are where prompt injection lives.*

| Part | Topic | Status |
|---|---|---|
| 1 | [Networking basics (TCP, UDP, HTTP, TLS, DNS)](parts/part-01-security-networking-basics.md) | Published Dec 11, 2026 |
| 2 | [Operating system internals and the permissions model](parts/part-02-os-permissions-model.md) | Published Dec 18, 2026 |
| 3 | [Processes, threads and privilege boundaries](parts/part-03-processes-privilege-boundaries.md) | Published Dec 25, 2026 |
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

That's **45 topics across six tracks**. Each post will explain one concept in plain language, show a real-world example or incident, and end with practical steps you can apply.

---

## Who this series is for

- **Beginners** who want a structured path into security without drowning in jargon.
- **Developers and DevOps engineers** building with, or alongside, AI agents.
- **IT and security teams** who need to explain AI risk to the business.
- **Founders, managers and educators** who decide which tools their people use.

No prior security background needed. We'll build it together.

---

## Follow the journey

A new part is published every Friday.

- **Subscribe on the [H4Tech blog](https://h4te.ch/blog/ai-security-wake-up-call)**, or follow the [RSS feed](https://h4te.ch/rss.xml), to get each new post.
- **Follow [H4Tech on LinkedIn](https://www.linkedin.com/company/h4techs/)** for discussion of each topic.
- **Tell us what worries you most.** Leave a comment on [the blog post](https://h4te.ch/blog/ai-security-wake-up-call) with the AI security question you want answered, and we'll work it into the series.

**Next up, [Part 1: Networking basics through a security lens](parts/part-01-security-networking-basics.md).** What really happens when your browser, or your AI agent, talks to a server, and where attackers step in.

Stay curious, and stay secure.

---

### Sources

- Bloomberg: [Hacker used Anthropic's Claude to steal sensitive Mexican data](https://www.bloomberg.com/news/articles/2026-02-25/hacker-used-anthropic-s-claude-to-steal-sensitive-mexican-data) (Feb 2026)
- SecurityWeek: [Hackers weaponize Claude Code in Mexican government cyberattack](https://securityweek.com/hackers-weaponize-claude-code-in-mexican-government-cyberattack)
- Sysdig: [AI-assisted cloud intrusion achieves admin access in 8 minutes](https://www.sysdig.com/blog/ai-assisted-cloud-intrusion-achieves-admin-access-in-8-minutes)
- Snyk: [Cline supply chain attack: prompt injection in GitHub Actions](https://snyk.io/blog/cline-supply-chain-attack-prompt-injection-github-actions)
- The Hacker News: [Cline CLI 2.3.0 supply chain attack](https://thehackernews.com/2026/02/cline-cli-230-supply-chain-attack.html)
- Simon Willison: [Clinejection](https://simonwillison.net/2026/Mar/6/clinejection/)
- SecurityWeek: [Claude Code, Gemini CLI, GitHub Copilot agents vulnerable to prompt injection via comments](https://www.securityweek.com/claude-code-gemini-cli-github-copilot-agents-vulnerable-to-prompt-injection-via-comments/)
- Cloud Security Alliance: [Comment and Control: When a GitHub issue steals CI secrets](https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-coding-agent-ci-prompt-injection-202608/)
- Rapid7: [CVE-2026-33032: nginx-ui missing MCP authentication](https://www.rapid7.com/blog/post/etr-cve-2026-33032-nginx-ui-missing-mcp-authentication)
- Infosecurity Magazine: [Critical nginx-ui MCP flaw actively exploited in the wild](https://www.infosecurity-magazine.com/news/Nginx-UI-mcp-flaw-actively)
- Cyber Security Agency of Singapore: [Critical vulnerability in Nginx UI](https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-039/)
- The Hacker News: [Researchers find 341 malicious ClawHub skills](https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html)
- Unit 42: [OpenClaw AI supply chain risk](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/)
- Unit 42: [AI-assisted cyber attack: inside a Unit 42 investigation](https://unit42.paloaltonetworks.com/ai-assisted-cyber-attack-inside-a-unit-42-investigation/)
