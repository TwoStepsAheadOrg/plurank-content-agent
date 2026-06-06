# Security Policy

## Secrets

Do not commit API keys, private datasets, client campaign files, model artifacts, generated customer outputs, or credentials. Use `.env` for local development and a deployment secret manager for production.

The following paths are intentionally ignored:

- `.env`, `.env.*`
- `models/`
- `artifacts/`
- `outputs/`
- `uploads/`
- `*.joblib`, `*.pkl`

## Reporting

Open a private security advisory or contact the TwoStepsAheadOrg maintainers if you find:

- secret exposure risk
- prompt injection paths that can exfiltrate secrets
- unsafe file path handling
- training data leakage
- generated content that bypasses configured safety review

## Maintainer Checklist

- Rotate any key that was accidentally committed.
- Review generated marketing content before publication.
- Do not train on private client data in the public repository.
- Keep `OPENAI_STRICT_MODE=true` in production environments that must fail closed when no API key is configured.
