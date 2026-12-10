# ProtocolZero

Paste a failed CI/CD build log. Get back what went wrong, why, and what to try next.

That's it. No dashboard, no account, no stored history — one API call in, one answer out.

**Live demo:** https://protocolzero-web.onrender.com/

## How it works

1. You paste a raw build/test log.
2. The backend trims it (long logs are cut at 8,000 characters) and sends it to an AI model in **one** call, with a strict prompt: pick exactly one failure type from a fixed list, reply with JSON only.
3. The reply comes back as JSON: `failure_type`, `root_cause`, `fixes`, `confidence`, `verdict`, `validation_notes`, plus how long it took.

AI replies are not always clean JSON. The backend tries to parse it, falls back to searching the reply for a JSON block, and if that fails too, returns a safe fallback diagnosis instead of breaking.

**Why one call?** My first version used four AI calls in a row (classify → find cause → suggest fixes → validate). It was slower, cost more per request, and each step inherited the previous step's mistakes. One constrained call is faster and cheaper. The trade-off is losing a dedicated second-opinion step.

## Run it locally

Backend:

```bash
cd backend
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Put your key in `backend/.env` (never commit this file):

```
OPENROUTER_API_KEY=your_key_here
```

```bash
uvicorn main:app --reload --port 8000
```

Frontend:

```bash
cd frontend
npm install
npm start
```

UI runs on `http://localhost:3000`, API on `http://localhost:8000`. In production the frontend points at the backend through the `REACT_APP_API_URL` environment variable (see `render.yaml`).

## API

- `GET /` — health check
- `POST /analyze` — body: `{"log": "<paste a log>"}`

Response fields: `failure_type`, `root_cause`, `fixes`, `confidence`, `verdict`, `validation_notes`, `processing_time_ms`.

Empty logs return `400`. Logs longer than 8,000 characters are trimmed before sending.

## Deploy

Deployed on Render (free tier) via `render.yaml` — one backend service + one static frontend. Full steps in [DEPLOY.md](DEPLOY.md). Note: the free backend sleeps when idle, so the first request after a while can be slow.

## Honest limits

- **Logs can contain secrets.** Sending them to an external AI model is a privacy risk. In production I would redact tokens before sending and put the API behind auth. Right now there is none.
- The confidence score comes from the model itself. It is a guess, not a measurement.
- No history, no accounts, nothing saved. By design for now.
- If the AI provider is down or rate-limited, you get the fallback diagnosis, not a clean error. Turning that into a proper `502` is a known fix I still owe.

## Stack

- Backend: Python, FastAPI, Pydantic — one OpenRouter call per request
- Frontend: React (Create React App)
- Hosting: Render
