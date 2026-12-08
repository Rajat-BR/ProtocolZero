# Deploy on Render (free)

Two free services: a Python Web Service (backend) and a Static Site (frontend).
Only the backend uses free instance hours.

## One-click (Blueprint)

`render.yaml` defines both services and wires the frontend to the backend.

1. Dashboard → **New → Blueprint** → select this repo.
2. Render creates both services.
3. When prompted, paste `OPENROUTER_API_KEY`.
4. Open the **static site** URL — that is the public site.

If the page loads but **Run Diagnosis** fails, set `REACT_APP_API_URL` on the static
site to the backend URL and redeploy with a cleared build cache.

## Manual setup

### Backend (Web Service)

- Root Directory: `backend`
- Runtime: **Python**
- Build Command: `pip install -r requirements.txt`
- Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
- Instance Type: **Free**
- Environment variable: `OPENROUTER_API_KEY` (secret)
- Health Check Path: `/`

### Frontend (Static Site)

- Root Directory: `frontend`
- Build Command: `npm ci && npm run build`
- Publish Directory: `build`
- Environment variable: `REACT_APP_API_URL` = the backend URL (no trailing slash)

## Keep the backend awake

Free web services sleep after 15 minutes without traffic. Add a free monitor at
https://uptimerobot.com:

- Type: **HTTP(s)**
- URL: the backend URL
- Interval: **5 minutes**

> The free plan grants 750 instance hours/month — enough for **one** web service
> running 24/7. Don't keep two free backends awake at once.
