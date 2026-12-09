# POC: Zero-Cost PR Static Analysis Gate (Python & Bash)

Demonstrates the unified scanner [`machonis7/static-analysis-scanner`](https://github.com/machonis7/static-analysis-scanner)
(`ghcr.io/machonis7/unified-static-scanner`) as a pull-request gate for Python and Bash.
Evaluation and recommendation: [EVALUATION.md](https://github.com/machonis7/static-analysis-scanner/blob/main/docs/EVALUATION.md).

## Gate

- Workflow: [`.github/workflows/pr-gate.yml`](.github/workflows/pr-gate.yml) → reusable `scan.yml@v1`
- Required check (branch ruleset on `main`): `static-analysis / Unified Static Scanner`
- Tools: Ruff, Bandit, Vulture, Opengrep cross-file taint rules, ShellCheck, Gitleaks, jscpd
- Only findings on lines changed by the PR are reported; results appear as PR annotations (reviewdog),
  in the job summary and as SARIF artifacts (no GitHub Advanced Security needed).

## Demo scenarios

| Requirement | Pull request | Expected result |
|---|---|---|
| Cross-file taint (Flask request → shell, SQL, pickle, file path) | [#10](https://github.com/machonis7/poc-codeql-python/pull/10) | blocked |
| Hardcoded secrets | [#11](https://github.com/machonis7/poc-codeql-python/pull/11) | blocked |
| PEP 8, complexity, duplication, dead code, bug patterns | [#12](https://github.com/machonis7/poc-codeql-python/pull/12) | blocked by F821/B006/F841, rest advisory |
| New code only: clean change in a file with legacy defects | [#13](https://github.com/machonis7/poc-codeql-python/pull/13) | passes |
| All-in-one showcase | [#14](https://github.com/machonis7/poc-codeql-python/pull/14) | blocked |

`app/legacy_reports.py` on `main` intentionally contains pre-existing defects (technical debt baseline).
A private copy without GitHub Code Security is at `machonis7/poc-private-sarif-test` (PR #1).
