from pydantic import BaseModel, Field

from plurank_content_agent.taxonomy import ContentType, normalize_category, normalize_channel


class ContentBrief(BaseModel):
    brand: str = Field(min_length=1, max_length=120)
    topic: str = Field(min_length=1, max_length=280)
    objective: str = Field(min_length=1, max_length=180)
    audience: str = Field(min_length=1, max_length=180)
    channel: str = "instagram"
    category: str | None = None
    content_types: list[ContentType] = Field(default_factory=lambda: ["text"])
    locale: str = "ko-KR"
    tone: str = "clear, credible, conversion-aware"
    constraints: list[str] = Field(default_factory=list)
    examples: list[str] = Field(default_factory=list)

    def normalized_category(self) -> str:
        return normalize_category(self.category)

    def normalized_channel(self) -> str:
        return normalize_channel(self.channel)


class TextVariant(BaseModel):
    headline: str
    body: str
    call_to_action: str


class ImagePrompt(BaseModel):
    title: str
    prompt: str
    negative_prompt: str
    aspect_ratio: str = "4:5"


class VideoBrief(BaseModel):
    title: str
    hook: str
    beat_sheet: list[str]
    caption: str
    duration_seconds: int = 30


class ContentPackage(BaseModel):
    provider: str
    model: str
    brand: str
    category: str
    channel: str
    strategy_summary: str
    text_variants: list[TextVariant] = Field(default_factory=list)
    image_prompts: list[ImagePrompt] = Field(default_factory=list)
    video_briefs: list[VideoBrief] = Field(default_factory=list)
    safety_notes: list[str] = Field(default_factory=list)


class ClassificationResult(BaseModel):
    category: str
    confidence: float
    source: str


class TrainingRunRequest(BaseModel):
    dataset_path: str
    output_dir: str = "models/category-classifier"


class TrainingRunResponse(BaseModel):
    output_dir: str
    examples: int
    categories: list[str]
    artifact_path: str
