# Checklist: users, files and permissions

From [Part 2: Users, Files and Permissions](https://h4te.ch/blog/os-permissions-model#do-this-now). To track progress, paste this list into a GitHub issue, where the boxes can be ticked.

**Your machine**

- [ ] **Key folders are locked down:** `700` on `~/.ssh`, `600` on private keys and credential files.
  *Check:* folders show `drwx------`, and private keys and credential files show `-rw-------`:
  ```bash
  ls -ld ~/.ssh ~/.aws ~/.kube 2>/dev/null
  ls -l ~/.ssh ~/.aws 2>/dev/null
  ```
- [ ] **Your everyday account isn't root or admin**, and `sudo` asks for a password.
  *Check:* `sudo -l` shows no `NOPASSWD: ALL`.
- [ ] **Few plain-text credentials are left in your home folder.** Use single sign-on, the system keychain or a credential helper, and SSH keys with a passphrase or on a hardware key.
- [ ] **Startup files hold nothing you don't recognise:** `~/.bashrc`, `~/.zshrc`, `~/.profile`, login items and scheduled tasks.
- [ ] **Your home folder has a recent backup with versions.**
  *Check:* you've restored a file from it.

**Your agents**

- [ ] **"Skip all permissions" modes are used only in a disposable sandbox.**
  *Check:* any matches here were in one:
  ```bash
  grep -cE "dangerously-skip-permissions|--yolo|trust-all-tools" ~/.zsh_history ~/.bash_history 2>/dev/null
  ```
- [ ] **Agents run with only the project mounted**, in a dev container, container or virtual machine.
  *Check:* `ls ~/.ssh ~/.aws` from inside finds none of your keys.

**Packages**

- [ ] **Install scripts are off by default**, and turned on only for packages that need them.
  *Check:* `npm config get ignore-scripts` prints `true`.
