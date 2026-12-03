## Adding Paths to `$PATH`

The shell searches the directories in `PATH` from left to right when locating an executable. To put a directory first for the current shell and its child processes:

```bash
export PATH="$HOME/.npm-global/bin:$PATH"
```

To prepend more than one directory, separate them with colons:

```bash
export PATH="$HOME/.local/bin:/usr/local/bin:$PATH"
```

These changes last for the current shell session. To apply them in future sessions, add the appropriate line to your shell's startup file, such as `~/.bashrc`, `~/.profile`, or `~/.zshrc`, depending on your shell and how it is launched.

Avoid `eval` for simple path updates: it executes a string as shell code and can introduce security problems if that string contains untrusted input. In GitHub Actions, use `GITHUB_PATH` to add a directory for subsequent steps in the same job:

```yaml
- name: Add a tool directory to PATH
  run: echo "$HOME/.local/bin" >> "$GITHUB_PATH"
```
