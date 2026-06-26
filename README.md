# Career Roadmaps — 3D Interactive Journeys

An interactive website that presents software career roadmaps as **3D animated
journeys**. Each role (frontend, backend, data science, cybersecurity, DevOps) becomes
an **ascending helix** of glowing milestone stations. The camera climbs the spiral
between steps, and each station reveals its **level & duration**, **skills**,
**projects**, and **interview-prep** topics.

- **Backend:** a single self-contained Python file — `api/index.py`. It holds all
  roadmap content, exposes a small JSON API, **and** serves the entire frontend inline.
  No `templates/` or `static/` folders, nothing extra to bundle.
- **Frontend:** Three.js + GSAP loaded straight from a CDN (no build step). Renders the
  3D helix, animates camera fly-throughs, and drives an HTML overlay (role selector,
  milestone rail, detail card).
- **Deploy:** one-click on Vercel via `vercel.json` + `requirements.txt`.

## Project layout

```
api/
  index.py          # the whole app: Flask + roadmap data + JSON API + inline 3D frontend
vercel.json         # routes every request to the Python function
requirements.txt    # flask
```

## Run locally

```bash
pip install -r requirements.txt
python api/index.py
```

Then open <http://localhost:5000>.

### Controls

- **Drag** to orbit · **scroll** to step between milestones
- **Click** a station, use the **‹ Prev / Next ›** buttons, the left **milestone rail**,
  or the **arrow keys**

## API endpoints

- `GET /api/roadmaps` — list of roles for the selector
- `GET /api/roadmap/<role_id>` — full roadmap (e.g. `/api/roadmap/frontend`)
- `GET /api/health` — health check

## Deploy to Vercel

The repo is ready to deploy as-is:

1. Push to GitHub and **Import Project** in the Vercel dashboard, **or** run the CLI:

   ```bash
   npm i -g vercel
   vercel        # preview deploy
   vercel --prod # production deploy
   ```

2. `vercel.json` rewrites all routes to `api/index.py`, which Vercel builds with the
   Python runtime (`@vercel/python`). Because the frontend is served inline from the
   Python file, there are no static assets to bundle.

No environment variables or API keys are required — all roadmap content is curated
inside `api/index.py`.

## Customizing roadmaps

Edit the `ROADMAPS` dictionary in [`api/index.py`](api/index.py). Each role has a list
of `milestones`, and each milestone has `title`, `level`, `duration`, `summary`,
`skills`, `projects`, and `interview` fields. Add a new role by adding an entry and
listing its id in `ROLE_ORDER`.
