# Security Policy

## Supported versions
Reports are accepted for the latest code on `main`.

## Reporting
Do not publish exploitable details, credentials, or personal data in public issues. Use GitHub private vulnerability reporting when available, or contact the maintainer through the profile for a private channel. Include affected commit, Python/dependency versions, impact, and reproduction steps.

## Scope
Bot tokens and OpenRouter keys are sensitive secrets: keep them in environment variables, rotate exposed credentials, validate Telegram updates, and apply rate limits. Never commit secrets. This project has not undergone an independent security audit.