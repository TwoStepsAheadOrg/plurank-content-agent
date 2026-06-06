from __future__ import annotations

import json
from typing import Protocol

from openai import OpenAI

from plurank_content_agent.schemas import (
    ContentBrief,
    ContentPackage,
    ImagePrompt,
    TextVariant,
    VideoBrief,
)
from plurank_content_agent.settings import Settings


class ContentGenerator(Protocol):
    def generate(self, brief: ContentBrief, category: str) -> ContentPackage:
        """Generate a structured marketing content package."""


class LocalPreviewGenerator:
    """Deterministic generator for CI, demos, and no-secret local development."""

    provider = "local-preview"
    model = "local-template-v1"

    def generate(self, brief: ContentBrief, category: str) -> ContentPackage:
        channel = brief.normalized_channel()
        strategy = (
            f"{brief.brand} should frame '{brief.topic}' for {brief.audience} with a "
            f"{brief.tone} voice, then move the audience toward {brief.objective}."
        )
        text_variants: list[TextVariant] = []
        image_prompts: list[ImagePrompt] = []
        video_briefs: list[VideoBrief] = []

        if "text" in brief.content_types:
            text_variants = [
                TextVariant(
                    headline=f"{brief.topic}: what {brief.audience} should notice first",
                    body=(
                        f"{brief.brand} connects {brief.topic} to a practical next step: "
                        f"{brief.objective}. Keep the message specific to {category} and "
                        f"adapt the proof points for {channel}."
                    ),
                    call_to_action=f"Start with a {brief.brand} consultation",
                ),
                TextVariant(
                    headline=f"A sharper {category} play for {brief.audience}",
                    body=(
                        f"Use this campaign to turn curiosity into action. Lead with the "
                        f"problem, show the visible outcome, and make {brief.objective} "
                        f"feel like the obvious next move."
                    ),
                    call_to_action="Review the campaign brief",
                ),
            ]

        if "image" in brief.content_types:
            image_prompts = [
                ImagePrompt(
                    title=f"{brief.brand} {category} hero visual",
                    prompt=(
                        f"Editorial marketing image for {brief.brand}, topic '{brief.topic}', "
                        f"audience {brief.audience}, premium but practical composition, "
                        f"clear foreground subject, real-world context, no text overlays"
                    ),
                    negative_prompt=(
                        "stock photo cliches, distorted hands, unreadable text, fake UI"
                    ),
                )
            ]

        if "video" in brief.content_types:
            video_briefs = [
                VideoBrief(
                    title=f"{brief.topic} in 30 seconds",
                    hook=f"Most {brief.audience} miss this part of {brief.topic}.",
                    beat_sheet=[
                        "Open on the practical pain point.",
                        "Show the before-state in one concrete example.",
                        f"Introduce {brief.brand}'s recommended action.",
                        f"Close with a clear path to {brief.objective}.",
                    ],
                    caption=f"{brief.brand} explains {brief.topic} for {brief.audience}.",
                )
            ]

        return ContentPackage(
            provider=self.provider,
            model=self.model,
            brand=brief.brand,
            category=category,
            channel=channel,
            strategy_summary=strategy,
            text_variants=text_variants,
            image_prompts=image_prompts,
            video_briefs=video_briefs,
            safety_notes=[
                "Review regulated claims before publishing.",
                "Replace local-preview output with OpenAI generation for production campaigns.",
            ],
        )


class OpenAIContentGenerator:
    """OpenAI-backed generator using the Responses API when credentials are configured."""

    provider = "openai"

    def __init__(self, settings: Settings) -> None:
        if settings.openai_api_key is None:
            raise ValueError("OPENAI_API_KEY is required for OpenAIContentGenerator")
        self.model = settings.openai_model
        self.client = OpenAI(api_key=settings.openai_api_key.get_secret_value())
        self.local_fallback = LocalPreviewGenerator()

    def generate(self, brief: ContentBrief, category: str) -> ContentPackage:
        fallback = self.local_fallback.generate(brief, category)
        prompt = {
            "instruction": "Create a structured marketing content package.",
            "brand": brief.brand,
            "topic": brief.topic,
            "objective": brief.objective,
            "audience": brief.audience,
            "channel": brief.normalized_channel(),
            "category": category,
            "content_types": brief.content_types,
            "locale": brief.locale,
            "tone": brief.tone,
            "constraints": brief.constraints,
            "examples": brief.examples,
            "required_shape": ContentPackage.model_json_schema(),
        }
        response = self.client.responses.create(
            model=self.model,
            input=[
                {
                    "role": "system",
                    "content": (
                        "You are a production marketing strategist. Return concise, "
                        "publication-ready content. Never reveal API keys or private data."
                    ),
                },
                {"role": "user", "content": json.dumps(prompt, ensure_ascii=False)},
            ],
        )
        generated_text = getattr(response, "output_text", "") or ""
        if not generated_text:
            fallback.provider = self.provider
            fallback.model = self.model
            fallback.safety_notes.append(
                "OpenAI response did not include output_text; used template fallback."
            )
            return fallback

        fallback.provider = self.provider
        fallback.model = self.model
        fallback.strategy_summary = generated_text.strip()
        fallback.safety_notes.append(
            "OpenAI-generated summary should be reviewed before publication."
        )
        return fallback


def build_generator(settings: Settings) -> ContentGenerator:
    if settings.has_openai_key:
        return OpenAIContentGenerator(settings)
    if settings.openai_strict_mode:
        raise RuntimeError("OPENAI_API_KEY is required when OPENAI_STRICT_MODE=true")
    return LocalPreviewGenerator()
