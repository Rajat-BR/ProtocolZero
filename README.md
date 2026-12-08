# ProtocolZero

AI-powered CI/CD failure diagnosis. Paste a failed build/test log and get back the
failure type, root cause, suggested fixes, and a confidence score.

- `backend/` — FastAPI service (Python) that calls an AI model via OpenRouter.
- `frontend/` — React web UI.

## Run locally

Backend:

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

Add `OPENROUTER_API_KEY=...` to `backend/.env`.

Frontend:

```bash
cd frontend
npm install
npm start
```

UI at `http://localhost:3000`, API at `http://localhost:8000`.

## Deploy on Render (free)

Deploy as **two free services**: a Python Web Service (backend) and a Static Site
(frontend). Only the backend uses free instance hours.

### One-click (Blueprint)

`render.yaml` in the repo root defines both services and wires the frontend to the
backend automatically.

1. Dashboard → **New → Blueprint** → select `Rajat-BR/ProtocolZero`.
2. Render creates both services from `render.yaml`.
3. When prompted, paste your `OPENROUTER_API_KEY`.
4. Open the **static site** URL — that is your public site.

If the page loads but **Run Diagnosis** fails, set `REACT_APP_API_URL` on the static
site to the backend URL (e.g. `https://protocolzero-api.onrender.com`) and redeploy
with a cleared build cache.

### Manual setup (alternative)

#### Backend (Web Service)

- New → Web Service → connect this GitHub repo.
- Root Directory: `backend`
- Runtime: **Python**
- Build Command: `pip install -r requirements.txt`
- Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
- Instance Type: **Free**
- Environment variable: `OPENROUTER_API_KEY` = your key (mark it secret).
- Health Check Path: `/`
- Deploy, then copy the backend URL, e.g. `https://protocolzero-api.onrender.com`.

#### Frontend (Static Site)

- New → Static Site → same repo.
- Root Directory: `frontend`
- Build Command: `npm ci && npm run build`
- Publish Directory: `build`
- Environment variable: `REACT_APP_API_URL` = the backend URL (no trailing slash).
- Deploy. This is the public site URL.

### Keep the backend awake

Free web services sleep after 15 minutes without traffic. Create a free monitor at
https://uptimerobot.com:

- Type: **HTTP(s)**
- URL: your backend URL (e.g. `https://protocolzero-api.onrender.com/`)
- Interval: **5 minutes**

> The free plan grants 750 instance hours/month — enough for **one** web service
> running 24/7. Don't keep two free backends awake at once.
