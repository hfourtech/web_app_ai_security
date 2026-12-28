# Contributing

The most useful contributions are corrections: a rule that's wrong, out of date or too noisy. If following a rule would leave someone **less** safe, please report it privately, as described in [SECURITY.md](SECURITY.md).

## Report a wrong rule

[Open an issue](https://github.com/hfourtech/web_app_ai_security/issues/new) with:

- the rule's ID, such as `NET-1`,
- what it says or does, and what it should do instead,
- a source, or a few lines of code that show the problem.

If the skill reported something harmless or missed a real flaw, include a small sample that reproduces it. Remove real secrets, company names and private code first.

## Suggest a new rule

The skill covers topics the series has already published, so it grows a part at a time. The [roadmap](README.md#roadmap) shows what's coming. If your idea belongs to a later part, still send it, and we'll consider it when we write that part.

A good rule has:

- **What goes wrong:** a real incident, a CVE or a clear attack.
- **What to look for:** something that can be seen in code or configuration.
- **The fix:** what to do instead, and anything it might break.
- **A source:** official documentation or original research where possible.

Check first that an existing rule doesn't cover it. Extending one is better than adding a near-copy.

## Send a pull request

- **Skill rules** are in `skills/h4tech-ai-security/references/`. Follow the format of the rules around yours, and test any search command on a sample that has the flaw and one that doesn't.
- **Examples** should stay tiny: one flaw, standard library only, and a test in `examples/test_examples.py` that shows both the flaw and the fix. Never include real secrets.
- **Checklists** are maintained by H4 Tech and match the articles. Please open an issue instead of a pull request. For the articles and cheat sheets, comment on the [blog post](https://h4te.ch/series/ai-security) or open an issue.

Contributions to the skill and the examples are accepted under their MIT License ([skill](skills/h4tech-ai-security/LICENSE), [examples](examples/LICENSE)).

## Test the skill

From your clone, check the plugin files, then load the skill for one session:

```bash
claude plugin validate .
claude --plugin-dir ./skills/h4tech-ai-security
```
