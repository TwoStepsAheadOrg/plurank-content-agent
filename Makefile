.PHONY: install test lint backend frontend train generate

install:
	.venv/bin/python -m pip install -e ".[dev]"
	cd frontend && npm install

test:
	.venv/bin/python -m pytest -q
	cd frontend && npm test -- --run

lint:
	.venv/bin/ruff check .

backend:
	.venv/bin/uvicorn plurank_content_agent.api.app:app --host 127.0.0.1 --port 8000

frontend:
	cd frontend && npm run dev

train:
	.venv/bin/plurank-agent train data/examples/training.jsonl --output models/category-classifier

generate:
	.venv/bin/plurank-agent generate examples/brief.json --output outputs/package.json
