# Senior Auth Service

Production-style authentication API built with FastAPI, JWT, Docker, and CI.

## Why this project

This repository demonstrates backend engineering practices expected in real teams:

- Clear project structure and configuration management
- Typed API contracts and validation
- Automated tests (pytest)
- Containerized local development
- CI pipeline (GitHub Actions)

## Tech Stack

- Python 3.11
- FastAPI
- PyJWT
- Pytest
- Docker / Docker Compose
- GitHub Actions

## Architecture

- `app/main.py` - app bootstrap and router registration
- `app/api/health.py` - readiness and liveness endpoints
- `app/api/auth.py` - login and token verification endpoints
- `app/core/config.py` - environment-based settings
- `tests/` - API tests

## API Endpoints

- `GET /health/live` - service liveness
- `GET /health/ready` - readiness check
- `POST /auth/login` - issue JWT access token
- `POST /auth/verify` - validate JWT access token

## Run locally

### Option A - Python

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Option B - Docker

```bash
docker compose up --build
```

## Run tests

```bash
pytest -q
```

## Environment

Copy `.env.example` to `.env` and update values if needed.

## Interview talking points

- Why stateless JWT can simplify horizontal scaling
- Tradeoff: revocation complexity vs speed
- How CI prevents broken code from being merged
- Next step: add refresh tokens and role-based authorization
