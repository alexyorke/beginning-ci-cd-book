## Practical Git Commands for CI/CD

The following GitHub Actions steps illustrate common Git operations. Replace the example repository, branch, and file names with your own.

### Check out a repository

```yaml
- name: Check out code
  uses: actions/checkout@v4
  with:
    repository: your-org/your-repo
    ref: your-branch
```

### Configure the commit author

```yaml
- name: Configure Git user
  run: |
    git config user.name "GitHub Actions Bot"
    git config user.email "actions@github.com"
```

### Stage and commit a file

```yaml
- name: Stage updated file
  run: git add path/to/your/file.txt
- name: Commit changes
  run: git commit -m "Automated update"
```

`git commit` exits with a nonzero status if there are no staged changes. Check for changes before committing in a real workflow.

### Push a branch or tag

```yaml
- name: Push changes
  run: git push origin your-branch
- name: Create an annotated tag
  run: git tag -a v1.2.3 -m "Release v1.2.3"
- name: Push the tag
  run: git push origin v1.2.3
```

Pushing requires suitable repository permissions and must respect branch protection. An annotated tag points to a commit; pushing a tag does not merge a branch.

### Complete example

This manually triggered example commits a changed file to `main`, if there is one. Replace the placeholder operation and consider opening a pull request instead when direct pushes are restricted.

```yaml
name: Update generated file
on:
  workflow_dispatch:

permissions:
  contents: write

jobs:
  update:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          ref: main
      - name: Configure Git user
        run: |
          git config user.name "GitHub Actions Bot"
          git config user.email "actions@github.com"
      # Add steps here that update path/to/your/file.txt.
      - name: Commit and push if changed
        run: |
          git add path/to/your/file.txt
          if ! git diff --cached --quiet; then
            git commit -m "Automated update"
            git push origin HEAD:main
          fi
```
