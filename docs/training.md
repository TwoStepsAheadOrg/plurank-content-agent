# Training Pipeline

The first training track is intentionally lightweight and reproducible. It trains category intelligence from public-safe JSONL examples, then uses the resulting artifact to classify briefs before generation.

## JSONL Shape

Each row must contain:

```json
{
  "input_text": "clinic geo audit consultation demand",
  "category": "medical-beauty",
  "channel": "linkedin",
  "content_type": "text",
  "metadata": {
    "tone": "calm expert"
  }
}
```

## Commands

```bash
.venv/bin/plurank-agent validate-dataset data/examples/training.jsonl
.venv/bin/plurank-agent train data/examples/training.jsonl --output models/category-classifier
```

## Artifact Policy

Training artifacts are ignored because they may encode private data. Public maintainers should only commit synthetic or permissioned datasets.

## OpenAI Fine-Tuning

This project does not assume that the latest generation model is fine-tunable. The local classifier and dataset validation pipeline are designed to mature the data first. If OpenAI fine-tuning support is appropriate for a future supported model, maintainers can add an exporter that transforms validated examples into the required API format.
