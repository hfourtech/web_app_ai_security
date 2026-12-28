# Vulnerable examples

One tiny flaw per part, with its fix. Each `before.py` is **deliberately vulnerable**, so don't copy it into real code.

| Part | Flaw | Before | After | Skill rule |
|---|---|---|---|---|
| [1](https://h4te.ch/blog/security-networking-basics) | A link preview fetches any URL it's given (SSRF) | [before](part-01-ssrf/before.py) | [after](part-01-ssrf/after.py) | NET-1 |
| [2](https://h4te.ch/blog/os-permissions-model) | A saved token can be read by every user on the machine | [before](part-02-file-modes/before.py) | [after](part-02-file-modes/after.py) | PERM-1 |
| [3](https://h4te.ch/blog/processes-privilege-boundaries) | A plugin inherits every secret in the environment | [before](part-03-child-env/before.py) | [after](part-03-child-env/after.py) | BOX-5 |

## See them work

You need Python 3.9 or newer on macOS or Linux, and nothing else. From the root of the repo:

```bash
python3 examples/test_examples.py -v
```

Each test shows that the flaw is real in `before.py` and gone in `after.py`. The tests use fake secrets, temporary files and a small web server that only your machine can reach.

## Try the skill on them

In Claude Code, with the skill installed, run `/h4tech-ai-security examples/part-01-ssrf/before.py`. The file says it's vulnerable, so this shows what a report looks like rather than how well the skill finds flaws.

## Licence

[MIT](LICENSE).
