from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import joblib
from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

from plurank_content_agent.training.dataset import TrainingExample, load_training_examples


@dataclass(frozen=True)
class CategoryModelArtifact:
    pipeline: Pipeline
    labels: list[str]
    output_dir: Path
    examples: int

    def predict_category(self, text: str) -> str:
        prediction = self.pipeline.predict([text])[0]
        return str(prediction)

    def predict_confidence(self, text: str) -> float:
        if hasattr(self.pipeline, "predict_proba"):
            probabilities = self.pipeline.predict_proba([text])[0]
            return float(max(probabilities))
        return 1.0


def _build_pipeline(examples: list[TrainingExample]) -> Pipeline:
    labels = {example.category for example in examples}
    classifier: LogisticRegression | DummyClassifier
    if len(labels) == 1:
        classifier = DummyClassifier(strategy="most_frequent")
    else:
        classifier = LogisticRegression(max_iter=500, random_state=42)
    return Pipeline(
        steps=[
            ("vectorizer", TfidfVectorizer(ngram_range=(1, 2), min_df=1)),
            ("classifier", classifier),
        ]
    )


def train_category_model(dataset_path: Path, output_dir: Path) -> CategoryModelArtifact:
    examples = load_training_examples(dataset_path)
    texts = [example.to_context_line() for example in examples]
    labels = [example.category for example in examples]
    pipeline = _build_pipeline(examples)
    pipeline.fit(texts, labels)

    output_dir.mkdir(parents=True, exist_ok=True)
    joblib.dump(pipeline, output_dir / "classifier.joblib")
    metadata: dict[str, Any] = {
        "examples": len(examples),
        "labels": sorted(set(labels)),
        "dataset": str(dataset_path),
    }
    (output_dir / "metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    return CategoryModelArtifact(
        pipeline=pipeline,
        labels=metadata["labels"],
        output_dir=output_dir,
        examples=len(examples),
    )


def load_category_model(output_dir: Path) -> CategoryModelArtifact | None:
    classifier_path = output_dir / "classifier.joblib"
    metadata_path = output_dir / "metadata.json"
    if not classifier_path.exists() or not metadata_path.exists():
        return None
    pipeline = joblib.load(classifier_path)
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    return CategoryModelArtifact(
        pipeline=pipeline,
        labels=list(metadata["labels"]),
        output_dir=output_dir,
        examples=int(metadata["examples"]),
    )
