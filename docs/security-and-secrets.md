# Security And Secrets

## Golden Rule

Never put `OPENAI_API_KEY` or client campaign data in git.

## Local Development

Use:

```bash
cp .env.example .env
```

Then edit `.env` locally. `.env` is ignored by git.

## Production

Use your platform's secret manager and set:

- `OPENAI_API_KEY`
- `OPENAI_MODEL`
- `OPENAI_STRICT_MODE=true`

`OPENAI_STRICT_MODE=true` makes the backend fail closed when no API key is present.

## Prompt Safety

Generated marketing content can still be wrong. Review:

- medical, legal, financial, or regulated claims
- claims about performance or guaranteed outcomes
- content that references real customers or private examples
- image/video prompts that could imply false before-after evidence
