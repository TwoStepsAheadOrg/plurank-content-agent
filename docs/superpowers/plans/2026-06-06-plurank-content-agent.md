# Plurank Content Agent Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the initial full-stack Plurank Content Agent repository with backend generation APIs, training pipeline, frontend console, tests, and OSS submission documentation.

**Architecture:** Use a Python FastAPI backend with isolated services for taxonomy, generation providers, and training. Use a Vite React TypeScript frontend that talks to the backend through a small API client and remains useful as an operator console rather than a marketing landing page. Keep OpenAI keys outside git and make CI run without secrets via deterministic local preview mode.

**Tech Stack:** Python 3.11, FastAPI, Pydantic, OpenAI Python SDK, scikit-learn, Typer, React 19, Vite, TypeScript, Vitest, Testing Library, Ruff, Pytest.

---

### Task 1: Backend Tests And Configuration

**Files:**
- Create: `pyproject.toml`
- Create: `tests/test_classifier.py`
- Create: `tests/test_api.py`

- [x] **Step 1: Write failing classifier and API tests**

Tests define required behavior for JSONL validation, model training, API health, schema, and local multimodal generation.

- [x] **Step 2: Run tests to verify RED**

Run: `python -m pytest tests/test_classifier.py tests/test_api.py -q`
Expected: FAIL because `plurank_content_agent` modules do not exist.

### Task 2: Backend Core Implementation

**Files:**
- Create: `src/plurank_content_agent/settings.py`
- Create: `src/plurank_content_agent/taxonomy.py`
- Create: `src/plurank_content_agent/schemas.py`
- Create: `src/plurank_content_agent/generation.py`
- Create: `src/plurank_content_agent/training/dataset.py`
- Create: `src/plurank_content_agent/training/trainer.py`
- Create: `src/plurank_content_agent/api/app.py`
- Create: `src/plurank_content_agent/cli.py`

- [ ] **Step 1: Implement minimal backend modules**

Create Pydantic settings, request/response schemas, taxonomy constants, deterministic local generator, optional OpenAI provider, training dataset loader, classifier trainer, FastAPI routes, and Typer CLI.

- [ ] **Step 2: Run backend tests**

Run: `python -m pytest tests/test_classifier.py tests/test_api.py -q`
Expected: PASS.

### Task 3: Frontend Tests And UI

**Files:**
- Create: `frontend/package.json`
- Create: `frontend/vite.config.ts`
- Create: `frontend/src/App.test.tsx`
- Create: `frontend/src/App.tsx`
- Create: `frontend/src/api.ts`
- Create: `frontend/src/styles.css`

- [ ] **Step 1: Write frontend test before App implementation**

The test must assert that the console renders the generation workspace and submit button.

- [ ] **Step 2: Run frontend test to verify RED**

Run: `cd frontend && npm test -- --run`
Expected: FAIL before `App.tsx` exists.

- [ ] **Step 3: Implement console UI**

Build a dense, production-oriented operator console with brief fields, content type toggles, generation results, and training status panel.

- [ ] **Step 4: Run frontend tests and build**

Run: `cd frontend && npm test -- --run && npm run build`
Expected: PASS.

### Task 4: Documentation, Security, And CI

**Files:**
- Create: `README.md`
- Create: `.env.example`
- Create: `.gitignore`
- Create: `SECURITY.md`
- Create: `LICENSE`
- Create: `docs/ci/github-actions-ci.yml`
- Create: `docs/open-source-application.md`
- Create: `examples/brief.json`
- Create: `data/examples/training.jsonl`

- [ ] **Step 1: Add OSS-ready documentation**

Explain project value, architecture, quick start, API key safety, local preview mode, and Codex for Open Source relevance.

- [ ] **Step 2: Add CI and sample data**

The CI template installs Python and frontend dependencies, runs backend tests/lint, and builds/tests the frontend. Sample data must contain no secrets or private client material.

### Task 5: Verification And Push

- [ ] **Step 1: Run backend verification**

Run: `python -m pytest -q`
Expected: all backend tests pass.

- [ ] **Step 2: Run frontend verification**

Run: `cd frontend && npm test -- --run && npm run build`
Expected: all frontend tests and build pass.

- [ ] **Step 3: Run lint**

Run: `python -m ruff check .`
Expected: no lint errors.

- [ ] **Step 4: Push files to GitHub**

Use the GitHub connector to create the initial repository files in `TwoStepsAheadOrg/plurank-content-agent`.
