## Setting up Static Analysis in GitHub Actions for a React App

Static analysis checks code without running the application. The following example runs ESLint and Prettier on pushes and pull requests. It assumes the project has a committed lockfile and the tools are installed as development dependencies.

```yaml
name: Static analysis

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  static-analysis:
    runs-on: ubuntu-latest
    steps:
      - name: Check out code
        uses: actions/checkout@v4
      - name: Set up Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '20' # Choose a version supported by your project.
          cache: npm
      - name: Install dependencies
        run: npm ci
      - name: Run ESLint
        run: npx eslint src
      - name: Check formatting
        run: npx prettier --check .
```

Configure ESLint and Prettier for your project before enabling the workflow. Their commands return a nonzero exit status when they find errors, so the relevant step fails automatically. If the project has npm scripts for these checks, use those scripts instead of the `npx` commands.

To check stylesheets, install and configure Stylelint, then add a step such as:

```yaml
- name: Check stylesheets
  run: npx stylelint 'src/**/*.{css,scss}'
```

SonarQube can provide additional analysis. Configure a SonarQube project and the project's scan settings, store the token as a GitHub Actions secret, and add the scanner action according to your SonarQube installation's documentation. Review each tool's configuration and permissions before using it in a workflow.
