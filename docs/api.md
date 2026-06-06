# API Reference

## `GET /health`

Returns service status and active provider.

```json
{
  "service": "plurank-content-agent",
  "status": "ok",
  "provider": "local-preview"
}
```

## `GET /api/schema`

Returns supported categories, channels, content types, and configured model names.

## `POST /api/classify`

Accepts a campaign brief and returns the chosen category.

```json
{
  "brand": "Plurank",
  "topic": "GEO visibility audit for medical clinics",
  "objective": "book consultations",
  "audience": "clinic owners",
  "channel": "linkedin",
  "category": "medical-beauty",
  "content_types": ["text"]
}
```

## `POST /api/generate`

Accepts the same brief and returns a structured package containing text variants, image prompts, video briefs, and safety notes.

## `POST /api/training/runs`

Runs local category-model training from a JSONL dataset path inside `ALLOWED_TRAINING_ROOT`.

```json
{
  "dataset_path": "data/examples/training.jsonl",
  "output_dir": "models/category-classifier"
}
```
