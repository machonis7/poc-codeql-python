# POC: GitHub CodeQL (Python)

Demo repository comparing native **GitHub Code Scanning + CodeQL** (Advanced Setup, `security-and-quality` query suite) with **SonarQube**.

## Configuration

- `.github/codeql/codeql-config.yml` — `security-and-quality` query suite and `paths-ignore: ["tests/**"]`.
- `.github/workflows/codeql-poc.yml` — runs CodeQL on `push` and `pull_request` targeting `main`.
- Branch Ruleset on `main` — blocks PR merge on CodeQL Security alerts (`High`/`Critical`) or `Errors`.
