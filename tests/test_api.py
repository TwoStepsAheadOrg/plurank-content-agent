from fastapi.testclient import TestClient

from plurank_content_agent.api.app import create_app


def test_health_reports_service_metadata() -> None:
    client = TestClient(create_app())

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["service"] == "plurank-content-agent"
    assert response.json()["status"] == "ok"


def test_generate_content_returns_multimodal_package_without_api_key() -> None:
    client = TestClient(create_app())

    response = client.post(
        "/api/generate",
        json={
            "brand": "Plurank",
            "topic": "GEO visibility audit for medical clinics",
            "objective": "book consultations",
            "audience": "clinic owners",
            "channel": "linkedin",
            "category": "medical-beauty",
            "content_types": ["text", "image", "video"],
        },
    )

    body = response.json()

    assert response.status_code == 200
    assert body["provider"] in {"local-preview", "openai"}
    assert body["category"] == "medical-beauty"
    assert body["text_variants"]
    assert body["image_prompts"]
    assert body["video_briefs"]
    assert "OPENAI_API_KEY" not in str(body)


def test_schema_exposes_content_taxonomy() -> None:
    client = TestClient(create_app())

    response = client.get("/api/schema")

    assert response.status_code == 200
    assert "medical-beauty" in response.json()["categories"]
    assert "instagram" in response.json()["channels"]
