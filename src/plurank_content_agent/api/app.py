from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from plurank_content_agent.generation import build_generator
from plurank_content_agent.schemas import (
    ClassificationResult,
    ContentBrief,
    ContentPackage,
    TrainingRunRequest,
    TrainingRunResponse,
)
from plurank_content_agent.settings import Settings
from plurank_content_agent.taxonomy import CATEGORIES, CHANNELS, CONTENT_TYPES
from plurank_content_agent.training.trainer import load_category_model, train_category_model


def _safe_training_path(root: Path, requested: str) -> Path:
    base = root.resolve()
    path = Path(requested)
    resolved = (base / path).resolve() if not path.is_absolute() else path.resolve()
    if base not in resolved.parents and resolved != base:
        raise HTTPException(status_code=400, detail="dataset path must stay inside allowed root")
    return resolved


def create_app(settings: Settings | None = None) -> FastAPI:
    runtime_settings = settings or Settings()
    app = FastAPI(
        title="Plurank Content Agent",
        version="0.1.0",
        summary="All-in-one marketing content agent with training and OpenAI generation support.",
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/health")
    def health() -> dict[str, str]:
        return {
            "service": "plurank-content-agent",
            "status": "ok",
            "provider": "openai" if runtime_settings.has_openai_key else "local-preview",
        }

    @app.get("/api/schema")
    def schema() -> dict[str, object]:
        return {
            "categories": CATEGORIES,
            "channels": CHANNELS,
            "content_types": CONTENT_TYPES,
            "default_model": runtime_settings.openai_model,
            "fallback_model": runtime_settings.openai_fallback_model,
        }

    @app.post("/api/classify", response_model=ClassificationResult)
    def classify(brief: ContentBrief) -> ClassificationResult:
        if brief.category:
            return ClassificationResult(
                category=brief.normalized_category(),
                confidence=1.0,
                source="brief",
            )
        artifact = load_category_model(runtime_settings.model_artifact_path)
        if artifact is not None:
            text = f"{brief.topic} {brief.objective} {brief.audience} {brief.channel}"
            return ClassificationResult(
                category=artifact.predict_category(text),
                confidence=artifact.predict_confidence(text),
                source="trained-classifier",
            )
        return ClassificationResult(
            category=brief.normalized_category(),
            confidence=0.3,
            source="default",
        )

    @app.post("/api/generate", response_model=ContentPackage)
    def generate(brief: ContentBrief) -> ContentPackage:
        classification = classify(brief)
        try:
            generator = build_generator(runtime_settings)
        except RuntimeError as exc:
            raise HTTPException(status_code=503, detail=str(exc)) from exc
        return generator.generate(brief, classification.category)

    @app.post("/api/training/runs", response_model=TrainingRunResponse)
    def train(request: TrainingRunRequest) -> TrainingRunResponse:
        dataset = _safe_training_path(runtime_settings.allowed_training_root, request.dataset_path)
        output = _safe_training_path(runtime_settings.allowed_training_root, request.output_dir)
        artifact = train_category_model(dataset, output)
        return TrainingRunResponse(
            output_dir=str(output),
            examples=artifact.examples,
            categories=artifact.labels,
            artifact_path=str(output / "classifier.joblib"),
        )

    return app


app = create_app()
