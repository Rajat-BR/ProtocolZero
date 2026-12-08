# ProtocolZero

AI-powered CI/CD failure diagnosis. Paste a failed build or test log and get back
the failure type, root cause, suggested fixes, and a confidence score.

## Stack

- **Backend** — FastAPI (Python), one AI call via OpenRouter
- **Frontend** — React

## Run

Backend:

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

Set `OPENROUTER_API_KEY` in `backend/.env`.

Frontend:

```bash
cd frontend
npm install
npm start
```

UI at `http://localhost:3000`, API at `http://localhost:8000`.

## API

- `GET /` — health check
- `POST /analyze` — body `{"log": "<paste a log>"}`

Response fields: `failure_type`, `root_cause`, `fixes`, `confidence`, `verdict`,
`validation_notes`, `processing_time_ms`.

Deployment: see [DEPLOY.md](DEPLOY.md).
