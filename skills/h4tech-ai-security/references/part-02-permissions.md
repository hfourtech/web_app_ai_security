# PERM: user, file and permission rules

From [Part 2: Users, Files and Permissions](https://h4te.ch/blog/os-permissions-model).

The idea behind all of these: every program runs as someone and can touch whatever that someone can. An AI agent you start runs as you.

## PERM-1: Keep secrets readable by their owner only

- **Look for:** private keys, credential files and `.env` files that a group or everyone can read. In a project (GNU and macOS `find`):
  ```bash
  find . \( -name ".env*" -o -name "*.pem" -o -name "*.key" -o -name "id_*" \) \
    -not -path "*/node_modules/*" -not -path "*/.git/*" -type f \( -perm -040 -o -perm -004 \)
  ```
  Example files with no real values, such as `.env.example`, are fine.
- **Fix:** `600` for files, `700` for their folders. If a service needs access, give it to that service's own user.
- **Also check:** whether a secret file is tracked by Git (`git ls-files | grep -E '(^|/)\.env|\.pem$|\.key$'`). If a real secret was committed, it has to be replaced. Deleting the file leaves it in the history.

## PERM-2: Never use `777` to fix a permissions error

- **Look for:** `chmod 777`, `chmod -R 777` and `chmod a+w` in scripts, Dockerfiles and CI files.
- **Fix:** find which user needs access, then use `chown` or a shared group with the smallest mode that works.

## PERM-3: Don't run as root without a reason

- **Look for:** Dockerfiles with no `USER`, systemd units with no `User=`, and scheduled jobs or CI runners running as root.
- **Fix:** create a dedicated user with access only to what the service needs. CI runners that build code from outside pull requests are the most urgent, because they run untrusted code.

## PERM-4: Keep `sudo` rules narrow

- **Look for:** `NOPASSWD: ALL`, and passwordless rules for programs that can open a shell or edit any file, such as editors, `find`, `tar`, `docker` or an interpreter.
- **Fix:** allow one exact command, by full path, and only for the accounts that need it.

## PERM-5: Keep long-lived credentials out of plain-text files

- **Look for:** permanent access keys in config files, `.npmrc`, scripts or setup instructions.
- **Fix:** short-lived credentials (cloud single sign-on, OIDC in CI), the operating system's keychain, or a credential helper.

## PERM-6: Never skip an agent's permission checks on a real machine

- **Look for:** `--dangerously-skip-permissions`, `--yolo` or `--trust-all-tools` in scripts, aliases, CI files and docs:
  ```bash
  grep -rnE -e "--dangerously-skip-permissions|--yolo|--trust-all-tools" . --exclude-dir=node_modules --exclude-dir=.git
  ```
- **Fix:** use these only in a disposable container or virtual machine that holds no credentials beyond the task. An agent's approval prompt belongs to the app, not the operating system, so don't count it as a barrier.

## PERM-7: Give an agent only the project

- **Look for:** agent containers or dev containers that mount the home folder, `~/.ssh`, `~/.aws` or `/`.
- **Fix:** mount only the project folder. Add a narrowly scoped credential only if the task needs one.

## PERM-8: Don't let packages run code at install time by default

The Nx malware of August 2025 started from an npm install script.

- **Look for:** npm projects and CI jobs that install with scripts on.
- **Fix:** put `ignore-scripts=true` in `.npmrc`, or use `npm ci --ignore-scripts`. Then run the build step by hand for the few packages that need it. Warn the user first: packages with native code can break, and npm also skips the project's own `pre` and `post` scripts.

## PERM-9: Watch startup files

- **Look for:** code or install steps that write to `~/.bashrc`, `~/.zshrc`, `~/.profile`, login items or scheduled tasks. It's a common way for malware to stay on a machine.
- **Fix:** remove it, or tell the user exactly what is added and why.

## PERM-10: Make deletion safe

An unquoted `~` or an empty variable in `rm -rf` has wiped home folders.

- **Look for:** `rm -rf $VAR/...`, unquoted paths, and cleanup scripts that build a path from input.
- **Fix:** quote the path, stop if the variable is empty (`"${DIR:?}"`), and check that the resolved path is inside the folder you expect.
