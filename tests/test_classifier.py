from pathlib import Path

from plurank_content_agent.training.dataset import TrainingExample, load_training_examples
from plurank_content_agent.training.trainer import train_category_model


def test_load_training_examples_rejects_incomplete_jsonl(tmp_path: Path) -> None:
    dataset = tmp_path / "bad.jsonl"
    dataset.write_text('{"input_text":"clinic launch"}\n', encoding="utf-8")

    try:
        load_training_examples(dataset)
    except ValueError as exc:
        assert "category" in str(exc)
    else:
        raise AssertionError("expected invalid training row to fail")


def test_train_category_model_predicts_seen_marketing_categories(tmp_path: Path) -> None:
    dataset = tmp_path / "training.jsonl"
    dataset.write_text(
        "\n".join(
            [
                '{"input_text":"k-beauty clinic before after care",'
                '"category":"medical-beauty","channel":"instagram","content_type":"text"}',
                '{"input_text":"dermatology botox appointment campaign",'
                '"category":"medical-beauty","channel":"blog","content_type":"text"}',
                '{"input_text":"saas onboarding retention playbook",'
                '"category":"b2b-saas","channel":"linkedin","content_type":"text"}',
                '{"input_text":"pipeline automation analytics dashboard",'
                '"category":"b2b-saas","channel":"email","content_type":"text"}',
            ]
        ),
        encoding="utf-8",
    )

    artifact = train_category_model(dataset, tmp_path / "model")

    assert artifact.predict_category("botox skin clinic instagram caption") == "medical-beauty"
    assert artifact.predict_category("analytics onboarding email for software buyers") == "b2b-saas"
    assert (tmp_path / "model" / "classifier.joblib").exists()


def test_training_example_builds_generation_context() -> None:
    example = TrainingExample(
        input_text="launch post for a premium clinic",
        category="medical-beauty",
        channel="instagram",
        content_type="image",
        metadata={"tone": "calm expert"},
    )

    assert "medical-beauty" in example.to_context_line()
    assert "calm expert" in example.to_context_line()
