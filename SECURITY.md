# Security policy

## Report privately

Email **info@h4tech.com** with "Security" in the subject if you find:

- a rule, fix or setting in this repo that would leave someone less safe if they followed it,
- a way to make the skill cause harm, such as leaking secrets or running commands the user didn't ask for,
- a sign that this repo or the plugin has been tampered with,
- a real secret or personal data published here by mistake.

Tell us which file or rule it's about, what could happen and how to reproduce it. Please don't include real secrets, and give us a chance to fix it before you share it publicly.

## Use a public issue instead

For rules that are out of date, too noisy or missing something, [open an issue](CONTRIBUTING.md#report-a-wrong-rule).

## What isn't a vulnerability here

- **The `before.py` files in [`examples/`](examples/README.md)** are vulnerable on purpose.
- **Flaws in other products**, including those the articles describe, should go to the maker of that product.
- **A flaw the skill missed in your own code** is worth a public issue, with a small sample. The skill is advice, not a guarantee.

## Which version is supported

Only the latest version on the `main` branch. If you copied the skill into a project, compare it with `main` now and then.
