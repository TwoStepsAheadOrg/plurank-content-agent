# Plurank Content Agent Design

## Goal

Build a public, open-source all-in-one project for TwoStepsAheadOrg that demonstrates a production-grade marketing content agent using current OpenAI models without committing API keys. The project must include backend APIs, a frontend operator console, trainable marketing category intelligence, sample data, tests, and documentation suitable for OpenAI Codex for Open Source submission.

## Product Scope

The first release is a working OSS starter that lets maintainers:

- Generate text, image prompt, and video brief packages from a marketing brief.
- Classify or infer marketing category, channel, and content type from examples.
- Train a local category model from public JSONL examples.
- Run the app without a secret key in local preview mode.
- Enable OpenAI generation by setting `OPENAI_API_KEY` outside the repository.

It does not train OpenAI foundation models directly. Instead, it provides a reproducible training structure for local category models and dataset exports that can later feed supported OpenAI fine-tuning workflows when model support and data maturity allow it.

## Architecture

The repository is a Python + React monorepo:

- `src/plurank_content_agent/` contains the FastAPI backend, OpenAI/local generation providers, taxonomy, training pipeline, and CLI.
- `frontend/` contains a Vite React TypeScript console for generation and training operations.
- `examples/` and `data/` contain public-safe briefs and JSONL training examples.
- `docs/` contains design, implementation plan, security notes, and Open Source Fund submission copy.

The backend is intentionally testable without network or secrets. `LocalPreviewGenerator` produces deterministic packages for demos and CI, while `OpenAIContentGenerator` uses the Responses API when `OPENAI_API_KEY` is present.

## Data Flow

1. The user submits a brief from the frontend or CLI.
2. The backend validates the brief with Pydantic models.
3. The category service uses explicit input first, then an optional trained classifier artifact, then taxonomy defaults.
4. The content generator builds a structured multimodal package.
5. If an API key exists, the OpenAI provider requests model output. If not, local preview mode returns deterministic output.
6. Training commands load JSONL examples, validate required fields, train a TF-IDF + logistic regression classifier, and persist a `classifier.joblib` artifact.

## Security

Secrets are never stored in source. `.env`, model artifacts, generated outputs, and local uploads are ignored. `.env.example` documents required variables. The README explicitly warns maintainers not to upload API keys, private client datasets, or generated artifacts containing confidential customer data.

## Testing

Backend tests cover JSONL validation, classifier training, API health, schema, and local content generation. Frontend tests cover the operator console rendering and request wiring. The repository includes a CI template for Python tests, linting, and frontend build/test jobs.
