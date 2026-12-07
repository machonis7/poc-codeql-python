# POC: Zero-Cost PR Static Analysis Gate (Python & Bash)

Proof-of-Concept repository demonstrating a $0, PR-native static analysis gate using [`ghcr.io/machonis7/unified-static-scanner:latest`](https://github.com/machonis7/static-analysis-scanner).

## Stack & Tools

- **Python:** `Ruff` (lint, bugbear, security, complexity) + `Bandit` (SAST SARIF)
- **Bash:** `ShellCheck` (converted to SARIF 2.1.0)
- **Secrets & Duplication:** `Gitleaks` + `jscpd`
- **PR Gate:** `.github/workflows/pr-gate.yml` + Branch Ruleset requiring `Unified Static Scanner`
