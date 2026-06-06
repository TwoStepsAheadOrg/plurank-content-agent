from __future__ import annotations

import json
from pathlib import Path
from typing import Annotated

import typer
from rich.console import Console

from plurank_content_agent.generation import build_generator
from plurank_content_agent.schemas import ContentBrief
from plurank_content_agent.settings import Settings
from plurank_content_agent.training.dataset import load_training_examples
from plurank_content_agent.training.trainer import train_category_model

app = typer.Typer(help="Plurank Content Agent CLI")
console = Console()


@app.command()
def train(
    dataset: Annotated[Path, typer.Argument(help="Path to JSONL training dataset.")],
    output: Annotated[
        Path,
        typer.Option(help="Output model directory."),
    ] = Path("models/category-classifier"),
) -> None:
    artifact = train_category_model(dataset, output)
    console.print(
        {
            "output_dir": str(artifact.output_dir),
            "examples": artifact.examples,
            "categories": artifact.labels,
        }
    )


@app.command()
def validate_dataset(
    dataset: Annotated[Path, typer.Argument(help="Path to JSONL training dataset.")],
) -> None:
    examples = load_training_examples(dataset)
    console.print(
        {
            "examples": len(examples),
            "categories": sorted({item.category for item in examples}),
        }
    )


@app.command()
def generate(
    brief_path: Annotated[Path, typer.Argument(help="Path to a JSON brief.")],
    output: Annotated[
        Path | None,
        typer.Option(help="Optional path to write generated package JSON."),
    ] = None,
) -> None:
    brief = ContentBrief.model_validate_json(brief_path.read_text(encoding="utf-8"))
    package = build_generator(Settings()).generate(brief, brief.normalized_category())
    payload = package.model_dump(mode="json")
    rendered = json.dumps(payload, ensure_ascii=False, indent=2)
    if output is None:
        console.print(rendered)
    else:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(rendered, encoding="utf-8")
        console.print({"output": str(output)})


if __name__ == "__main__":
    app()
