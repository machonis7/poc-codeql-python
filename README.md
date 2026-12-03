# POC: GitHub CodeQL (Python)

Демонстрационный репозиторий для сравнения нативного статического анализа **GitHub Code Scanning + CodeQL** (Advanced Setup, пакет правил `security-and-quality`) с **SonarQube**.

## Конфигурация

- `.github/codeql/codeql-config.yml` — пресет `security-and-quality` и исключение тестов (`paths-ignore: ["tests/**"]`).
- `.github/workflows/codeql-poc.yml` — запуск CodeQL на `push` и `pull_request` в ветку `main`.
- Branch Ruleset на `main` — блокирует merge PR при наличии CodeQL Security alerts (`High`/`Critical`) или `Errors`.
