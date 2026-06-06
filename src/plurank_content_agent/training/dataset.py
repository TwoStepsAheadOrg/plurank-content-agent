from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from pydantic import BaseModel, Field, ValidationError


class TrainingExample(BaseModel):
    input_text: str = Field(min_length=1)
    category: str = Field(min_length=1)
    channel: str = Field(min_length=1)
    content_type: str = Field(min_length=1)
    metadata: dict[str, Any] = Field(default_factory=dict)

    def to_context_line(self) -> str:
        metadata = ", ".join(f"{key}={value}" for key, value in sorted(self.metadata.items()))
        suffix = f" | {metadata}" if metadata else ""
        return (
            f"category={self.category} | channel={self.channel} | "
            f"content_type={self.content_type} | text={self.input_text}{suffix}"
        )


def load_training_examples(path: Path) -> list[TrainingExample]:
    if not path.exists():
        raise FileNotFoundError(f"Training dataset not found: {path}")

    examples: list[TrainingExample] = []
    for line_number, raw_line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw_line.strip()
        if not line:
            continue
        try:
            payload = json.loads(line)
            examples.append(TrainingExample.model_validate(payload))
        except json.JSONDecodeError as exc:
            raise ValueError(f"Line {line_number} is not valid JSON: {exc.msg}") from exc
        except ValidationError as exc:
            missing_fields = ", ".join(
                str(error["loc"][0]) for error in exc.errors() if error["type"] == "missing"
            )
            detail = missing_fields or exc.errors()[0]["msg"]
            raise ValueError(f"Line {line_number} is missing or invalid: {detail}") from exc

    if not examples:
        raise ValueError("Training dataset must contain at least one example")
    return examples
