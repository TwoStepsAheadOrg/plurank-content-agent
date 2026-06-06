# Codex For Open Source Application Notes

## Project

`TwoStepsAheadOrg/plurank-content-agent`

## Summary

Plurank Content Agent is an open-source, full-stack marketing agent that helps maintainers build AI-assisted content workflows using OpenAI models, reproducible local training, and a secret-safe public repository. It includes a FastAPI backend, React operator console, JSONL training validation, a trainable category classifier, local preview mode, tests, and a GitHub Actions CI template.

## Why API Credits Help

API credits would support:

- testing OpenAI-backed generation on real maintainer workflows
- evaluating category-specific prompt quality across marketing domains
- building pull-request review automation for prompt/schema changes
- creating release workflows that compare local preview output against OpenAI output

## Why Codex Helps

Codex is useful for:

- maintaining API and schema compatibility
- reviewing generated prompt and taxonomy changes
- triaging training data issues
- accelerating frontend/backend integration work
- improving security checks around keys and private artifacts

## Security Posture

The project runs without API keys in local preview mode. `.env`, model artifacts, generated outputs, and uploads are ignored. The README and security docs explicitly instruct maintainers to use environment variables or deployment secret managers.

## Maintainer Commitments

- Keep the repository public-safe.
- Avoid committing private client data.
- Keep tests runnable without secrets.
- Document OpenAI model assumptions and update them as official support changes.
