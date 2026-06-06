# Plurank Content Agent

Open-source all-in-one marketing content agent by TwoStepsAheadOrg.

Plurank Content Agent combines a FastAPI backend, a React operator console, and a trainable marketing category pipeline for producing text, image prompt, and video brief packages from structured campaign briefs. It is designed for maintainers who want to use current OpenAI models in real marketing workflows while keeping API keys, client data, model artifacts, and generated private outputs out of the public repository.

## Why This Exists

Marketing teams increasingly need agents that understand content categories, campaign objectives, channel conventions, and multimodal production formats. This project gives open-source maintainers a practical foundation for:

- Generating structured marketing packages from a brief.
- Classifying content by category, channel, and content type.
- Training a local category model from public-safe JSONL examples.
- Running a full frontend + backend stack without secrets.
- Enabling OpenAI generation only through environment variables.

The repository is intentionally public and secret-safe for OpenAI Codex for Open Source review.

## Architecture

```text
frontend/                     React + Vite operator console
src/plurank_content_agent/     FastAPI backend, schemas, generation providers
src/plurank_content_agent/training/
                              JSONL validation and trainable classifier pipeline
examples/                     Public-safe campaign briefs
data/examples/                Public-safe JSONL training data
docs/                         Design, API, training, and OSS submission notes
```

The backend uses a provider abstraction:

- `LocalPreviewGenerator`: deterministic output for CI, demos, and no-key local runs.
- `OpenAIContentGenerator`: uses the OpenAI Responses API when `OPENAI_API_KEY` is present.

The training pipeline uses `TfidfVectorizer` + `LogisticRegression` for category intelligence. It creates local artifacts under `models/`, which is ignored by git.

## Quick Start

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e ".[dev]"
cp .env.example .env
.venv/bin/uvicorn plurank_content_agent.api.app:app --host 127.0.0.1 --port 8000
```

In another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open `http://127.0.0.1:5173`.

## OpenAI Setup

Never commit API keys. Add them only to `.env` or your deployment secret manager:

```bash
OPENAI_API_KEY=<your-api-key>
OPENAI_MODEL=gpt-5.5
OPENAI_FALLBACK_MODEL=gpt-5.4-mini
```

Without `OPENAI_API_KEY`, the app uses `local-preview` mode so tests and demos remain reproducible.

## Training

Validate the sample data:

```bash
.venv/bin/plurank-agent validate-dataset data/examples/training.jsonl
```

Train a classifier:

```bash
.venv/bin/plurank-agent train data/examples/training.jsonl --output models/category-classifier
```

The generated `models/category-classifier/classifier.joblib` file is local-only and ignored.

## Generate From CLI

```bash
.venv/bin/plurank-agent generate examples/brief.json --output outputs/package.json
```

## API

- `GET /health`
- `GET /api/schema`
- `POST /api/classify`
- `POST /api/generate`
- `POST /api/training/runs`

See [docs/api.md](docs/api.md) for payload examples.

## Verification

```bash
.venv/bin/python -m pytest -q
.venv/bin/ruff check .
cd frontend && npm test -- --run && npm run build
```

A GitHub Actions template is available at `docs/ci/github-actions-ci.yml`. Copy it to
`.github/workflows/ci.yml` from an account or token with GitHub `workflow` scope when
you are ready to activate hosted CI.

## Repository Safety

The repository ignores:

- `.env` and secret files
- Python virtual environments
- Node dependencies and build outputs
- local training artifacts
- generated outputs and uploads

See [SECURITY.md](SECURITY.md) and [docs/security-and-secrets.md](docs/security-and-secrets.md).

## License

Apache-2.0
