# Checklist: getting started

From [Part 0: The AI Security Wake-Up Call](https://h4te.ch/blog/ai-security-wake-up-call#ten-things-you-can-start-this-week). To track progress, paste this list into a GitHub issue, where the boxes can be ticked.

**Know what you have**

- [ ] **Every AI tool and agent is on a list.** Include copilots, coding agents, browser agents, MCP servers and chatbot integrations.
- [ ] **Each one has its access written down:** data, secrets and systems. Anything it doesn't need has been removed.

**Limit what can go wrong**

- [ ] **No agent holds production credentials**, and destructive actions need a person's approval.
- [ ] **Everything an AI reads is treated as untrusted:** issues, pull requests, emails, web pages, documents and logs.
- [ ] **No MCP server or agent control panel is on the internet** without strong authentication.
- [ ] **Secrets are in a vault**, not in code or CI variables, and tokens are short-lived where possible.
- [ ] **MFA is on for every account**, phishing-resistant where you can.

**Keep it that way**

- [ ] **Internet-facing systems are patched first.**
- [ ] **Plugins, skills and packages are vetted** before installing, and versions are pinned.
- [ ] **Identity, cloud and agent activity is logged**, and a named person looks at it.
