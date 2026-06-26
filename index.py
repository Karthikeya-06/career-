"""
3D Interactive Career Roadmaps — single-file Flask app.

Everything lives in this one Python file: the Flask app, the curated roadmap
content, a small JSON API, and the entire Three.js + GSAP frontend (served inline
as HTML — no templates/ or static/ folders, nothing to bundle).

Run locally:
    pip install -r requirements.txt
    python api/index.py
    open http://localhost:5000

On Vercel the module-level ``app`` object is imported by @vercel/python and every
route is rewritten to this function via vercel.json.
"""

import os

from flask import Flask, Response, jsonify

app = Flask(__name__)


# --------------------------------------------------------------------------- #
# Curated roadmap content.
#
# Each role:       id, title, color, icon, tagline, milestones[]
# Each milestone:  title, level, duration, summary, skills[], projects[], interview[]
# --------------------------------------------------------------------------- #
ROADMAPS = {
    "frontend": {
        "id": "frontend",
        "title": "Frontend Engineer",
        "color": "#38bdf8",
        "icon": "🎨",
        "tagline": "Craft fast, accessible, delightful user interfaces.",
        "milestones": [
            {
                "title": "HTML & CSS Foundations",
                "level": "Beginner",
                "duration": "3–4 weeks",
                "summary": "Structure content semantically and style responsive, accessible layouts.",
                "skills": [
                    "Semantic HTML & accessibility (ARIA, landmarks)",
                    "CSS box model, Flexbox, Grid",
                    "Responsive design & media queries",
                    "Modern CSS (custom properties, clamp, container queries)",
                ],
                "projects": [
                    "Pixel-perfect responsive landing page",
                    "Accessible multi-column dashboard layout (no JS)",
                ],
                "interview": [
                    "Explain the CSS box model and box-sizing",
                    "How does specificity / the cascade resolve conflicts?",
                    "When would you use Grid vs Flexbox?",
                ],
            },
            {
                "title": "JavaScript & the DOM",
                "level": "Beginner",
                "duration": "5–6 weeks",
                "summary": "Make pages interactive with modern, idiomatic JavaScript.",
                "skills": [
                    "ES6+ syntax, closures, prototypes",
                    "DOM manipulation & event delegation",
                    "Async: promises, async/await, fetch",
                    "Modules & the event loop",
                ],
                "projects": [
                    "Vanilla-JS to-do app with localStorage",
                    "Live search box hitting a public REST API",
                ],
                "interview": [
                    "Explain the event loop, microtasks vs macrotasks",
                    "What is a closure and where is it useful?",
                    "Difference between == and ===, var/let/const",
                ],
            },
            {
                "title": "A UI Framework (React)",
                "level": "Intermediate",
                "duration": "6–8 weeks",
                "summary": "Build component-driven UIs with a modern framework.",
                "skills": [
                    "Components, props, JSX",
                    "Hooks: useState, useEffect, useMemo",
                    "Lists, keys, conditional rendering",
                    "Composition & reusable component patterns",
                ],
                "projects": [
                    "Reusable component library (buttons, modals, tabs)",
                    "Weather app consuming a public API",
                ],
                "interview": [
                    "How does the virtual DOM / reconciliation work?",
                    "Rules of hooks and why they exist",
                    "Controlled vs uncontrolled components",
                ],
            },
            {
                "title": "State & Data Fetching",
                "level": "Intermediate",
                "duration": "4–5 weeks",
                "summary": "Manage application state and server data cleanly.",
                "skills": [
                    "Local vs global state (Context, Redux, Zustand)",
                    "Data fetching & caching (React Query / SWR)",
                    "Routing (React Router / file-based)",
                    "Forms & validation",
                ],
                "projects": [
                    "Authenticated CRUD app with optimistic updates",
                    "Paginated, filterable product catalog",
                ],
                "interview": [
                    "When do you reach for global state vs local?",
                    "How do you avoid unnecessary re-renders?",
                    "Strategies for caching and invalidating server data",
                ],
            },
            {
                "title": "Tooling & Testing",
                "level": "Intermediate",
                "duration": "3–4 weeks",
                "summary": "Ship with confidence using modern build and test tooling.",
                "skills": [
                    "Bundlers & dev servers (Vite, esbuild)",
                    "TypeScript fundamentals",
                    "Unit & component tests (Vitest/Jest, Testing Library)",
                    "Linting & formatting (ESLint, Prettier)",
                ],
                "projects": [
                    "Add TypeScript + tests to an existing app",
                    "Set up CI that lints and runs tests on every PR",
                ],
                "interview": [
                    "What do you unit test vs integration test in a UI?",
                    "Benefits of TypeScript in a frontend codebase",
                    "How does tree-shaking reduce bundle size?",
                ],
            },
            {
                "title": "Performance & Deployment",
                "level": "Advanced",
                "duration": "3–4 weeks",
                "summary": "Measure, optimize, and ship to production.",
                "skills": [
                    "Core Web Vitals (LCP, CLS, INP)",
                    "Code splitting & lazy loading",
                    "Image/asset optimization & caching",
                    "Deploying to Vercel/Netlify, CI/CD",
                ],
                "projects": [
                    "Audit and optimize a slow page with Lighthouse",
                    "Deploy a production app with a CI/CD pipeline",
                ],
                "interview": [
                    "How would you diagnose a slow first paint?",
                    "Explain code splitting and when to use it",
                    "What causes layout shift and how to fix it?",
                ],
            },
        ],
    },
    "backend": {
        "id": "backend",
        "title": "Backend Engineer",
        "color": "#34d399",
        "icon": "⚙️",
        "tagline": "Design reliable APIs, data, and services at scale.",
        "milestones": [
            {
                "title": "Language & Runtime",
                "level": "Beginner",
                "duration": "4–6 weeks",
                "summary": "Get fluent in a backend language and its ecosystem.",
                "skills": [
                    "A language: Python, Node, Go or Java",
                    "Data structures & algorithms basics",
                    "Package management & project structure",
                    "Testing fundamentals",
                ],
                "projects": [
                    "CLI tool that processes files/data",
                    "Small library published to a package registry",
                ],
                "interview": [
                    "Walk through time/space complexity of a solution",
                    "How does memory management work in your language?",
                    "Explain synchronous vs asynchronous execution",
                ],
            },
            {
                "title": "HTTP & REST APIs",
                "level": "Beginner",
                "duration": "4–5 weeks",
                "summary": "Build and document HTTP services correctly.",
                "skills": [
                    "HTTP methods, status codes, headers",
                    "REST design & resource modeling",
                    "Request validation & error handling",
                    "OpenAPI / API documentation",
                ],
                "projects": [
                    "REST API for a blog (CRUD + pagination)",
                    "Documented API with OpenAPI/Swagger",
                ],
                "interview": [
                    "Idempotency: which HTTP methods and why?",
                    "REST vs RPC vs GraphQL trade-offs",
                    "How do you version an API?",
                ],
            },
            {
                "title": "Databases & ORMs",
                "level": "Intermediate",
                "duration": "5–6 weeks",
                "summary": "Model, query, and persist data efficiently.",
                "skills": [
                    "SQL & relational modeling, normalization",
                    "Indexes & query optimization",
                    "Transactions & ACID",
                    "ORMs and when to drop to raw SQL",
                ],
                "projects": [
                    "Schema + migrations for a multi-table app",
                    "Optimize a slow query with proper indexes",
                ],
                "interview": [
                    "Explain ACID and isolation levels",
                    "When would you denormalize?",
                    "SQL vs NoSQL: how do you choose?",
                ],
            },
            {
                "title": "Auth & Security",
                "level": "Intermediate",
                "duration": "3–4 weeks",
                "summary": "Protect users and data with sound security practices.",
                "skills": [
                    "Authentication vs authorization",
                    "Sessions, JWT, OAuth2 / OIDC",
                    "Password hashing & secrets management",
                    "OWASP Top 10 mitigations",
                ],
                "projects": [
                    "Role-based auth with JWT + refresh tokens",
                    "OAuth login with a third-party provider",
                ],
                "interview": [
                    "Sessions vs JWT: trade-offs",
                    "How do you safely store passwords?",
                    "How would you prevent SQL injection / XSS?",
                ],
            },
            {
                "title": "Caching, Queues & Scaling",
                "level": "Advanced",
                "duration": "4–5 weeks",
                "summary": "Keep services fast and resilient under load.",
                "skills": [
                    "Caching (Redis, CDN, HTTP caching)",
                    "Message queues & async workers",
                    "Horizontal scaling & load balancing",
                    "Rate limiting & idempotency",
                ],
                "projects": [
                    "Add Redis caching to a hot endpoint",
                    "Background job processing with a queue",
                ],
                "interview": [
                    "Cache invalidation strategies and pitfalls",
                    "When do you introduce a message queue?",
                    "How would you design for 10x traffic?",
                ],
            },
            {
                "title": "Observability & Deployment",
                "level": "Advanced",
                "duration": "3–4 weeks",
                "summary": "Operate services you can see, debug, and trust.",
                "skills": [
                    "Logging, metrics, tracing",
                    "Health checks & graceful shutdown",
                    "Containers & CI/CD",
                    "Incident response basics",
                ],
                "projects": [
                    "Instrument a service with metrics + structured logs",
                    "Containerize and deploy with a CI/CD pipeline",
                ],
                "interview": [
                    "What do you monitor in production?",
                    "How do you debug a latency spike?",
                    "Blue-green vs canary deployments",
                ],
            },
        ],
    },
    "data-science": {
        "id": "data-science",
        "title": "Data Scientist",
        "color": "#a78bfa",
        "icon": "📊",
        "tagline": "Turn raw data into models, insight, and decisions.",
        "milestones": [
            {
                "title": "Python & Math",
                "level": "Beginner",
                "duration": "5–6 weeks",
                "summary": "Build the numerical and statistical foundation.",
                "skills": [
                    "Python, NumPy",
                    "Linear algebra & calculus basics",
                    "Probability & statistics",
                    "Jupyter / notebook workflows",
                ],
                "projects": [
                    "Statistical analysis of a public dataset",
                    "Implement gradient descent from scratch",
                ],
                "interview": [
                    "Explain mean vs median vs mode trade-offs",
                    "What is a p-value and what isn't it?",
                    "Bias-variance trade-off",
                ],
            },
            {
                "title": "Data Wrangling",
                "level": "Beginner",
                "duration": "4–5 weeks",
                "summary": "Clean, join, and shape messy real-world data.",
                "skills": [
                    "pandas (groupby, merge, reshape)",
                    "SQL for analytics",
                    "Handling missing/dirty data",
                    "Feature engineering",
                ],
                "projects": [
                    "End-to-end cleaning pipeline for a messy CSV",
                    "Analytics queries on a relational dataset",
                ],
                "interview": [
                    "How do you handle missing data?",
                    "Window functions in SQL — give an example",
                    "How do you detect and treat outliers?",
                ],
            },
            {
                "title": "Visualization & EDA",
                "level": "Intermediate",
                "duration": "3–4 weeks",
                "summary": "Explore data and communicate findings clearly.",
                "skills": [
                    "matplotlib / seaborn / plotly",
                    "Exploratory data analysis",
                    "Dashboards & storytelling",
                    "Correlation vs causation",
                ],
                "projects": [
                    "EDA report with charts and insights",
                    "Interactive dashboard for a KPI",
                ],
                "interview": [
                    "Which chart for which data type?",
                    "How do you spot a misleading visualization?",
                    "Walk me through your EDA process",
                ],
            },
            {
                "title": "Machine Learning Fundamentals",
                "level": "Intermediate",
                "duration": "6–8 weeks",
                "summary": "Train, evaluate, and reason about classic models.",
                "skills": [
                    "Regression & classification",
                    "Train/test split, cross-validation",
                    "Metrics (accuracy, precision/recall, ROC-AUC)",
                    "scikit-learn pipelines",
                ],
                "projects": [
                    "Predictive model with proper evaluation",
                    "Compare 3 models on the same task",
                ],
                "interview": [
                    "Precision vs recall — when does each matter?",
                    "How do you handle class imbalance?",
                    "What causes overfitting and how to reduce it?",
                ],
            },
            {
                "title": "Deep Learning",
                "level": "Advanced",
                "duration": "6–8 weeks",
                "summary": "Build neural networks for complex data.",
                "skills": [
                    "Neural network fundamentals",
                    "PyTorch or TensorFlow",
                    "CNNs / RNNs / transformers basics",
                    "Regularization & optimization",
                ],
                "projects": [
                    "Image classifier with a CNN",
                    "Fine-tune a pretrained model",
                ],
                "interview": [
                    "Why are activation functions non-linear?",
                    "Explain backpropagation at a high level",
                    "What is transfer learning and why use it?",
                ],
            },
            {
                "title": "MLOps & Deployment",
                "level": "Advanced",
                "duration": "4–5 weeks",
                "summary": "Ship and maintain models in production.",
                "skills": [
                    "Model serving & APIs",
                    "Experiment tracking & versioning",
                    "Monitoring drift & retraining",
                    "Reproducible pipelines",
                ],
                "projects": [
                    "Serve a model behind a REST API",
                    "Track experiments and register a model",
                ],
                "interview": [
                    "How do you detect model drift?",
                    "What makes an ML pipeline reproducible?",
                    "How would you A/B test a model?",
                ],
            },
        ],
    },
    "cybersecurity": {
        "id": "cybersecurity",
        "title": "Cybersecurity Engineer",
        "color": "#f87171",
        "icon": "🛡️",
        "tagline": "Defend systems by thinking like an attacker.",
        "milestones": [
            {
                "title": "Networking & OS",
                "level": "Beginner",
                "duration": "4–6 weeks",
                "summary": "Understand the systems you'll defend and attack.",
                "skills": [
                    "TCP/IP, DNS, HTTP(S)",
                    "Linux administration & the shell",
                    "Processes, permissions, file systems",
                    "Virtualization & lab setup",
                ],
                "projects": [
                    "Build a home lab with VMs and a network",
                    "Capture and analyze traffic with Wireshark",
                ],
                "interview": [
                    "Walk through what happens when you load a URL",
                    "Explain the TCP three-way handshake",
                    "How do Linux file permissions work?",
                ],
            },
            {
                "title": "Security Fundamentals",
                "level": "Beginner",
                "duration": "3–4 weeks",
                "summary": "Learn the core principles and cryptography basics.",
                "skills": [
                    "CIA triad, threat modeling",
                    "Symmetric vs asymmetric crypto",
                    "Hashing, TLS, certificates",
                    "Authentication & access control",
                ],
                "projects": [
                    "Threat model for a small web app",
                    "Set up TLS with a real certificate",
                ],
                "interview": [
                    "Difference between encryption and hashing",
                    "How does TLS establish trust?",
                    "What is defense in depth?",
                ],
            },
            {
                "title": "Web Application Security",
                "level": "Intermediate",
                "duration": "5–6 weeks",
                "summary": "Find and fix the most common web vulnerabilities.",
                "skills": [
                    "OWASP Top 10",
                    "XSS, CSRF, SQL injection",
                    "Auth & session flaws",
                    "Burp Suite & proxying",
                ],
                "projects": [
                    "Exploit & patch a deliberately vulnerable app",
                    "Write a secure-code review checklist",
                ],
                "interview": [
                    "How does a stored XSS attack work?",
                    "CSRF: how do you prevent it?",
                    "How would you secure a login flow?",
                ],
            },
            {
                "title": "Offensive Security",
                "level": "Intermediate",
                "duration": "6–8 weeks",
                "summary": "Assess systems through ethical penetration testing.",
                "skills": [
                    "Reconnaissance & scanning (nmap)",
                    "Exploitation frameworks (Metasploit)",
                    "Privilege escalation",
                    "Reporting & responsible disclosure",
                ],
                "projects": [
                    "Complete CTF challenges (legal platforms)",
                    "Pentest a lab network and write a report",
                ],
                "interview": [
                    "Outline the phases of a penetration test",
                    "What is privilege escalation?",
                    "How do you scope an engagement ethically?",
                ],
            },
            {
                "title": "Defensive Security (Blue Team)",
                "level": "Advanced",
                "duration": "4–5 weeks",
                "summary": "Detect, respond to, and contain threats.",
                "skills": [
                    "SIEM & log analysis",
                    "Intrusion detection (IDS/IPS)",
                    "Incident response & forensics",
                    "Threat intelligence",
                ],
                "projects": [
                    "Build detection rules in a SIEM",
                    "Run an incident-response tabletop exercise",
                ],
                "interview": [
                    "Walk through your incident-response process",
                    "What signals indicate a compromise?",
                    "How do you reduce alert fatigue?",
                ],
            },
            {
                "title": "Cloud & Compliance",
                "level": "Advanced",
                "duration": "4–5 weeks",
                "summary": "Secure cloud workloads and meet standards.",
                "skills": [
                    "Cloud security (IAM, network, secrets)",
                    "Container & Kubernetes security",
                    "Compliance frameworks (SOC2, ISO 27001)",
                    "Security automation (DevSecOps)",
                ],
                "projects": [
                    "Harden a cloud account against misconfig",
                    "Add security scanning to a CI/CD pipeline",
                ],
                "interview": [
                    "Least privilege in cloud IAM — how?",
                    "How do you manage secrets at scale?",
                    "What is shift-left security?",
                ],
            },
        ],
    },
    "devops": {
        "id": "devops",
        "title": "DevOps Engineer",
        "color": "#fbbf24",
        "icon": "🚀",
        "tagline": "Automate delivery and run reliable infrastructure.",
        "milestones": [
            {
                "title": "Linux & Scripting",
                "level": "Beginner",
                "duration": "4–5 weeks",
                "summary": "Master the command line and automate the boring parts.",
                "skills": [
                    "Linux administration",
                    "Bash / Python scripting",
                    "Networking basics",
                    "Process & service management",
                ],
                "projects": [
                    "Automate server setup with a shell script",
                    "Cron-driven backup & log-rotation tool",
                ],
                "interview": [
                    "How do you debug a service that won't start?",
                    "Explain file permissions and ownership",
                    "What does a reverse proxy do?",
                ],
            },
            {
                "title": "Version Control & CI/CD",
                "level": "Beginner",
                "duration": "3–4 weeks",
                "summary": "Build automated paths from commit to production.",
                "skills": [
                    "Git workflows & branching",
                    "CI pipelines (GitHub Actions, GitLab CI)",
                    "Automated testing gates",
                    "Artifact & release management",
                ],
                "projects": [
                    "CI pipeline that tests and builds on every push",
                    "Automated release with semantic versioning",
                ],
                "interview": [
                    "Describe a good branching strategy",
                    "What belongs in CI vs CD?",
                    "How do you roll back a bad release?",
                ],
            },
            {
                "title": "Containers (Docker)",
                "level": "Intermediate",
                "duration": "3–4 weeks",
                "summary": "Package applications for portable, reproducible runs.",
                "skills": [
                    "Docker images & layers",
                    "Multi-stage builds",
                    "Docker Compose",
                    "Image registries & scanning",
                ],
                "projects": [
                    "Containerize a multi-service app with Compose",
                    "Optimize an image for size and security",
                ],
                "interview": [
                    "Container vs virtual machine",
                    "How do you keep images small?",
                    "What is a multi-stage build?",
                ],
            },
            {
                "title": "Orchestration (Kubernetes)",
                "level": "Intermediate",
                "duration": "6–8 weeks",
                "summary": "Run and scale containers across a cluster.",
                "skills": [
                    "Pods, deployments, services",
                    "ConfigMaps, secrets, ingress",
                    "Scaling & self-healing",
                    "Helm & manifests",
                ],
                "projects": [
                    "Deploy an app to Kubernetes with autoscaling",
                    "Package a service as a Helm chart",
                ],
                "interview": [
                    "What problems does Kubernetes solve?",
                    "Explain a rolling update",
                    "How does a service discover pods?",
                ],
            },
            {
                "title": "Infrastructure as Code",
                "level": "Advanced",
                "duration": "4–5 weeks",
                "summary": "Provision infrastructure declaratively and safely.",
                "skills": [
                    "Terraform / Pulumi",
                    "State management & modules",
                    "Cloud provider basics (AWS/GCP/Azure)",
                    "Configuration management (Ansible)",
                ],
                "projects": [
                    "Provision a full environment with Terraform",
                    "Reusable IaC module for a common stack",
                ],
                "interview": [
                    "Why is IaC better than clicking the console?",
                    "How do you manage Terraform state safely?",
                    "Immutable vs mutable infrastructure",
                ],
            },
            {
                "title": "Monitoring & SRE",
                "level": "Advanced",
                "duration": "3–4 weeks",
                "summary": "Keep systems reliable with data and good practices.",
                "skills": [
                    "Metrics, logs, traces (Prometheus, Grafana)",
                    "Alerting & on-call",
                    "SLIs, SLOs, error budgets",
                    "Capacity planning & chaos testing",
                ],
                "projects": [
                    "Dashboards + alerts for a live service",
                    "Define SLOs and an error budget policy",
                ],
                "interview": [
                    "What are SLIs, SLOs and error budgets?",
                    "How do you design actionable alerts?",
                    "Walk through handling a production outage",
                ],
            },
        ],
    },
}

# Display order for the role selector.
ROLE_ORDER = ["frontend", "backend", "data-science", "cybersecurity", "devops"]


# --------------------------------------------------------------------------- #
# API routes
# --------------------------------------------------------------------------- #
@app.route("/api/roadmaps")
def list_roadmaps():
    """Lightweight list used to build the role selector."""
    roles = []
    for role_id in ROLE_ORDER:
        r = ROADMAPS[role_id]
        roles.append(
            {
                "id": r["id"],
                "title": r["title"],
                "color": r["color"],
                "icon": r["icon"],
                "tagline": r["tagline"],
                "count": len(r["milestones"]),
            }
        )
    return jsonify({"roles": roles})


@app.route("/api/roadmap/<role_id>")
def get_roadmap(role_id):
    roadmap = ROADMAPS.get(role_id)
    if roadmap is None:
        return jsonify({"error": "Unknown role", "id": role_id}), 404
    return jsonify(roadmap)


@app.route("/api/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/")
def index():
    return Response(PAGE_HTML, mimetype="text/html")


# --------------------------------------------------------------------------- #
# Frontend — the entire 3D app, served inline.
# Three.js + GSAP load from a CDN via an importmap, so there is no build step
# and nothing extra to bundle for Vercel.
# --------------------------------------------------------------------------- #
PAGE_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>Career Roadmaps · 3D Journeys</title>
  <meta name="description" content="Explore interactive 3D career roadmaps for software roles — frontend, backend, data science, cybersecurity, and DevOps." />
  <style>
    :root {
      --bg: #060814;
      --fg: #eef2ff;
      --muted: #8b93b5;
      --glass: rgba(16, 20, 38, 0.72);
      --glass-border: rgba(150, 168, 230, 0.16);
      --accent: #38bdf8;
      --radius: 16px;
      --shadow: 0 24px 70px rgba(0, 0, 0, 0.6);
    }
    * { box-sizing: border-box; }
    html, body {
      margin: 0; height: 100%; overflow: hidden;
      background: var(--bg); color: var(--fg);
      font-family: "Inter", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
      -webkit-font-smoothing: antialiased;
    }
    #scene { position: fixed; inset: 0; z-index: 0; }
    #scene canvas { display: block; }

    /* ---------- Boot overlay ---------- */
    .boot {
      position: fixed; inset: 0; z-index: 60;
      display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 18px;
      background: radial-gradient(circle at 50% 38%, #0b1228 0%, #060814 72%);
      transition: opacity .6s ease, visibility .6s ease;
    }
    .boot.is-hidden { opacity: 0; visibility: hidden; }
    .boot__spinner {
      width: 48px; height: 48px; border-radius: 50%;
      border: 3px solid rgba(255,255,255,.1); border-top-color: var(--accent);
      animation: spin .9s linear infinite;
    }
    .boot__text { color: var(--muted); letter-spacing: .05em; font-size: .95rem; }
    @keyframes spin { to { transform: rotate(360deg); } }

    /* ---------- Top bar: brand + role selector ---------- */
    .topbar {
      position: fixed; top: 0; left: 0; right: 0; z-index: 20;
      display: flex; align-items: center; justify-content: space-between; gap: 16px;
      padding: 16px 22px; pointer-events: none;
    }
    .topbar > * { pointer-events: auto; }
    .brand { display: flex; align-items: center; gap: 10px; }
    .brand__dot {
      width: 11px; height: 11px; border-radius: 50%;
      background: var(--accent); box-shadow: 0 0 16px var(--accent);
      transition: background .5s ease, box-shadow .5s ease;
    }
    .brand__name { font-weight: 800; letter-spacing: .01em; font-size: 1.05rem; }
    .brand__sub { font-size: .68rem; text-transform: uppercase; letter-spacing: .24em; color: var(--muted); }

    .roles {
      display: flex; gap: 6px; padding: 5px; border-radius: 999px;
      background: var(--glass); border: 1px solid var(--glass-border);
      backdrop-filter: blur(12px); flex-wrap: wrap; justify-content: flex-end;
    }
    .role-chip {
      appearance: none; border: 1px solid transparent; background: transparent;
      color: var(--muted); padding: 8px 14px; border-radius: 999px;
      font-size: .82rem; font-weight: 600; cursor: pointer; white-space: nowrap;
      display: inline-flex; align-items: center; gap: 7px;
      transition: color .2s ease, background .2s ease, border-color .2s ease;
    }
    .role-chip:hover { color: var(--fg); }
    .role-chip.is-active {
      color: #fff;
      background: color-mix(in srgb, var(--chip) 22%, transparent);
      border-color: color-mix(in srgb, var(--chip) 55%, transparent);
      box-shadow: 0 0 18px color-mix(in srgb, var(--chip) 35%, transparent);
    }
    .role-chip__icon { font-size: .95rem; line-height: 1; }

    /* ---------- Left stepper rail ---------- */
    .rail {
      position: fixed; top: 50%; left: 22px; transform: translateY(-50%);
      z-index: 20; display: flex; flex-direction: column; gap: 2px;
      padding: 14px 12px; border-radius: 18px;
      background: var(--glass); border: 1px solid var(--glass-border);
      backdrop-filter: blur(14px); box-shadow: var(--shadow);
      max-height: 78vh; overflow-y: auto;
    }
    .rail__head { font-size: .64rem; text-transform: uppercase; letter-spacing: .2em; color: var(--muted); margin: 2px 8px 8px; }
    .rail-step {
      appearance: none; border: none; background: transparent; cursor: pointer;
      display: flex; align-items: center; gap: 11px; text-align: left;
      padding: 8px 10px; border-radius: 12px; color: var(--muted);
      transition: background .2s ease, color .2s ease;
      max-width: 250px;
    }
    .rail-step:hover { background: rgba(255,255,255,.05); color: var(--fg); }
    .rail-step__num {
      flex: 0 0 auto; width: 26px; height: 26px; border-radius: 50%;
      display: grid; place-items: center; font-size: .74rem; font-weight: 700;
      border: 1.5px solid var(--glass-border); color: var(--muted);
      transition: all .25s ease;
    }
    .rail-step__txt { font-size: .82rem; font-weight: 600; line-height: 1.15; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
    .rail-step.is-done .rail-step__num { border-color: var(--accent); color: var(--accent); }
    .rail-step.is-active { color: #fff; }
    .rail-step.is-active .rail-step__num {
      background: var(--accent); border-color: var(--accent); color: #06101e;
      box-shadow: 0 0 16px var(--accent);
    }

    /* ---------- Bottom controls ---------- */
    .controls {
      position: fixed; bottom: 0; left: 0; right: 0; z-index: 20;
      display: flex; align-items: center; gap: 16px; padding: 18px 22px 22px;
      pointer-events: none;
    }
    .controls > * { pointer-events: auto; }
    .ctrl-btn {
      appearance: none; border: 1px solid var(--glass-border); background: var(--glass);
      color: var(--fg); padding: 11px 18px; border-radius: 12px;
      font-size: .9rem; font-weight: 600; cursor: pointer; backdrop-filter: blur(10px);
      transition: transform .15s ease, border-color .2s ease; white-space: nowrap;
    }
    .ctrl-btn:hover:not(:disabled) { transform: translateY(-1px); border-color: var(--accent); }
    .ctrl-btn:disabled { opacity: .4; cursor: not-allowed; }
    .progress { flex: 1; max-width: 620px; margin: 0 auto; }
    .progress__meta { display: flex; justify-content: space-between; font-size: .78rem; color: var(--muted); margin-bottom: 7px; letter-spacing: .03em; }
    .progress__role { color: var(--accent); font-weight: 700; }
    .progress__track { height: 5px; border-radius: 999px; background: rgba(255,255,255,.08); overflow: hidden; }
    .progress__bar {
      height: 100%; width: 0%; border-radius: 999px;
      background: linear-gradient(90deg, var(--accent), color-mix(in srgb, var(--accent) 40%, #fff));
      box-shadow: 0 0 12px var(--accent); transition: width .5s cubic-bezier(.4,0,.2,1);
    }

    /* ---------- Detail card ---------- */
    .panel {
      position: fixed; top: 50%; right: 22px; transform: translateY(-50%) translateX(calc(100% + 44px));
      z-index: 25; width: min(384px, calc(100vw - 44px)); max-height: 74vh; overflow-y: auto;
      padding: 26px 24px 24px; border-radius: var(--radius);
      background: var(--glass); border: 1px solid var(--glass-border);
      box-shadow: var(--shadow); backdrop-filter: blur(18px);
      transition: transform .55s cubic-bezier(.16,1,.3,1), opacity .4s ease; opacity: 0;
    }
    .panel.is-open { transform: translateY(-50%) translateX(0); opacity: 1; }
    .panel__close { position: absolute; top: 14px; right: 16px; border: none; background: transparent; color: var(--muted); font-size: 1.5rem; line-height: 1; cursor: pointer; }
    .panel__close:hover { color: var(--fg); }
    .panel__index { font-size: .78rem; font-weight: 700; letter-spacing: .18em; color: var(--accent); margin-bottom: 6px; }
    .panel__title { margin: 0 0 12px; font-size: 1.35rem; line-height: 1.2; }
    .panel__tags { display: flex; flex-wrap: wrap; gap: 7px; margin-bottom: 14px; }
    .chip {
      font-size: .72rem; font-weight: 600; padding: 4px 10px; border-radius: 999px;
      border: 1px solid var(--glass-border); color: var(--muted);
    }
    .chip--level { color: var(--accent); border-color: color-mix(in srgb, var(--accent) 45%, transparent); }
    .panel__summary { margin: 0 0 18px; color: var(--muted); font-size: .92rem; line-height: 1.5; }
    .panel__tabs { display: flex; gap: 6px; margin-bottom: 14px; border-bottom: 1px solid var(--glass-border); }
    .tab {
      appearance: none; border: none; background: transparent; color: var(--muted);
      font-size: .85rem; font-weight: 600; padding: 8px 10px; cursor: pointer;
      border-bottom: 2px solid transparent; margin-bottom: -1px;
      transition: color .2s ease, border-color .2s ease;
    }
    .tab:hover { color: var(--fg); }
    .tab.is-active { color: var(--accent); border-bottom-color: var(--accent); }
    .panel__list { list-style: none; margin: 0; padding: 0; display: grid; gap: 9px; }
    .panel__list.is-hidden { display: none; }
    .panel__list li {
      position: relative; padding: 10px 12px 10px 30px; border-radius: 10px;
      background: rgba(255,255,255,.04); font-size: .88rem; line-height: 1.4;
    }
    .panel__list li::before {
      content: ""; position: absolute; left: 12px; top: 15px; width: 7px; height: 7px;
      border-radius: 50%; background: var(--accent); box-shadow: 0 0 8px var(--accent);
    }

    /* ---------- Hint + error toast ---------- */
    .hint {
      position: fixed; top: 70px; left: 50%; transform: translateX(-50%); z-index: 15;
      font-size: .74rem; color: var(--muted); letter-spacing: .02em;
      background: rgba(10,14,28,.5); padding: 6px 13px; border-radius: 999px;
      backdrop-filter: blur(6px); transition: opacity .6s ease; pointer-events: none;
      border: 1px solid var(--glass-border);
    }
    .hint.is-hidden { opacity: 0; }
    .toast {
      position: fixed; top: 50%; left: 50%; transform: translate(-50%,-50%); z-index: 70;
      max-width: 360px; padding: 20px 24px; border-radius: var(--radius);
      background: var(--glass); border: 1px solid rgba(248,113,113,.5);
      box-shadow: var(--shadow); text-align: center; font-size: .92rem;
    }

    /* ---------- Responsive ---------- */
    @media (max-width: 820px) {
      .topbar { flex-direction: column; align-items: stretch; gap: 10px; padding: 12px 14px; }
      .roles { justify-content: flex-start; overflow-x: auto; flex-wrap: nowrap; }
      .rail { display: none; }
      .hint { display: none; }
      .panel { top: auto; bottom: 96px; right: 12px; left: 12px; width: auto; max-height: 44vh; transform: translateY(calc(100% + 140px)); }
      .panel.is-open { transform: translateY(0); }
      .controls { padding: 12px 12px 16px; gap: 10px; }
      .ctrl-btn { padding: 10px 13px; font-size: .82rem; }
    }
  </style>
  <script type="importmap">
    {
      "imports": {
        "three": "https://unpkg.com/three@0.160.0/build/three.module.js",
        "three/addons/": "https://unpkg.com/three@0.160.0/examples/jsm/",
        "gsap": "https://unpkg.com/gsap@3.12.5/index.js"
      }
    }
  </script>
</head>
<body>
  <div id="scene"></div>

  <div id="boot" class="boot">
    <div class="boot__spinner"></div>
    <p class="boot__text">Charting your roadmap…</p>
  </div>

  <header class="topbar">
    <div class="brand">
      <span class="brand__dot"></span>
      <span class="brand__name">Career&nbsp;Roadmaps</span>
      <span class="brand__sub">3D Journeys</span>
    </div>
    <nav id="roleNav" class="roles" aria-label="Choose a career roadmap"></nav>
  </header>

  <aside class="rail" aria-label="Milestones">
    <div class="rail__head">Milestones</div>
    <div id="railSteps"></div>
  </aside>

  <footer class="controls">
    <button id="prevBtn" class="ctrl-btn" aria-label="Previous step">‹ Prev</button>
    <div class="progress">
      <div class="progress__meta">
        <span id="stepLabel">Step 1 / 6</span>
        <span id="roleLabel" class="progress__role"></span>
      </div>
      <div class="progress__track"><div id="progressBar" class="progress__bar"></div></div>
    </div>
    <button id="nextBtn" class="ctrl-btn" aria-label="Next step">Next ›</button>
  </footer>

  <aside id="panel" class="panel" aria-live="polite">
    <button id="panelClose" class="panel__close" aria-label="Close details">×</button>
    <div class="panel__index" id="panelIndex">01</div>
    <h2 class="panel__title" id="panelTitle">Milestone</h2>
    <div class="panel__tags">
      <span class="chip chip--level" id="panelLevel">Beginner</span>
      <span class="chip" id="panelDuration">3–4 weeks</span>
    </div>
    <p class="panel__summary" id="panelSummary"></p>
    <div class="panel__tabs" role="tablist">
      <button class="tab is-active" data-tab="skills" role="tab">Skills</button>
      <button class="tab" data-tab="projects" role="tab">Projects</button>
      <button class="tab" data-tab="interview" role="tab">Interview</button>
    </div>
    <ul class="panel__list" id="listSkills" data-panel="skills"></ul>
    <ul class="panel__list is-hidden" id="listProjects" data-panel="projects"></ul>
    <ul class="panel__list is-hidden" id="listInterview" data-panel="interview"></ul>
  </aside>

  <div id="hint" class="hint">Drag to orbit · Scroll to step · Click a station, use ‹ › or arrow keys</div>

  <script type="module">
    import * as THREE from "three";
    import { OrbitControls } from "three/addons/controls/OrbitControls.js";
    import gsap from "gsap";

    /* ============================================================= *
     *  Career Roadmaps — ascending 3D helix journey
     *  Milestones are luminous stations on a rising helix; the
     *  camera climbs the spiral as you progress.
     * ============================================================= */

    const mount = document.getElementById("scene");
    const boot = document.getElementById("boot");

    // ---- Renderer ----
    const renderer = new THREE.WebGLRenderer({ antialias: true });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    renderer.setSize(window.innerWidth, window.innerHeight);
    mount.appendChild(renderer.domElement);

    // ---- Scene & camera ----
    const scene = new THREE.Scene();
    scene.background = new THREE.Color("#060814");
    scene.fog = new THREE.FogExp2("#060814", 0.018);

    const camera = new THREE.PerspectiveCamera(55, window.innerWidth / window.innerHeight, 0.1, 600);
    camera.position.set(0, 8, 26);

    const controls = new OrbitControls(camera, renderer.domElement);
    controls.enableDamping = true;
    controls.dampingFactor = 0.08;
    controls.minDistance = 6;
    controls.maxDistance = 90;
    controls.maxPolarAngle = Math.PI * 0.88;
    controls.enablePan = false;

    // ---- Lights ----
    scene.add(new THREE.AmbientLight(0x6070a0, 0.75));
    const keyLight = new THREE.DirectionalLight(0xffffff, 0.7);
    keyLight.position.set(10, 24, 14);
    scene.add(keyLight);
    const accentLight = new THREE.PointLight(0x38bdf8, 1.4, 140, 1.6);
    scene.add(accentLight);

    // ---- Starfield ----
    function makeStarfield() {
      const count = 1600;
      const positions = new Float32Array(count * 3);
      for (let i = 0; i < count; i++) {
        const r = 130 + Math.random() * 180;
        const theta = Math.random() * Math.PI * 2;
        const phi = Math.acos(2 * Math.random() - 1);
        positions[i * 3] = r * Math.sin(phi) * Math.cos(theta);
        positions[i * 3 + 1] = r * Math.cos(phi);
        positions[i * 3 + 2] = r * Math.sin(phi) * Math.sin(theta);
      }
      const geo = new THREE.BufferGeometry();
      geo.setAttribute("position", new THREE.BufferAttribute(positions, 3));
      const mat = new THREE.PointsMaterial({ color: 0x9fb0e0, size: 0.7, sizeAttenuation: true, transparent: true, opacity: 0.85 });
      return new THREE.Points(geo, mat);
    }
    const stars = makeStarfield();
    scene.add(stars);

    // ---- Grid floor (depth cue) ----
    const grid = new THREE.GridHelper(400, 80, 0x223055, 0x141c33);
    grid.position.y = -4;
    grid.material.transparent = true;
    grid.material.opacity = 0.35;
    scene.add(grid);

    // ---- State ----
    const roadmapGroup = new THREE.Group();
    scene.add(roadmapGroup);

    let nodes = [];          // { mesh, glow, ring, label, basePos, index }
    let currentRoadmap = null;
    let currentStep = 0;
    let accentColor = new THREE.Color("#38bdf8");

    const raycaster = new THREE.Raycaster();
    const pointer = new THREE.Vector2();

    // ---- Helix geometry ----
    const HELIX_RADIUS = 9;
    const HELIX_RISE = 5.2;     // vertical gap between stations
    const HELIX_TURN = 1.15;    // radians of rotation per station

    function helixPoint(i) {
      const a = i * HELIX_TURN;
      return new THREE.Vector3(
        Math.cos(a) * HELIX_RADIUS,
        i * HELIX_RISE,
        Math.sin(a) * HELIX_RADIUS
      );
    }

    // ---- Label sprite ----
    function makeLabel(text, index, color) {
      const canvas = document.createElement("canvas");
      const w = 512, h = 128;
      canvas.width = w; canvas.height = h;
      const ctx = canvas.getContext("2d");
      ctx.font = "bold 34px Inter, system-ui, sans-serif";
      ctx.textBaseline = "middle"; ctx.textAlign = "left";
      const num = String(index + 1).padStart(2, "0");
      ctx.fillStyle = color; ctx.fillText(num, 24, h / 2);
      ctx.fillStyle = "#eef2ff"; ctx.font = "600 30px Inter, system-ui, sans-serif";
      let label = text;
      if (label.length > 24) label = label.slice(0, 22) + "…";
      ctx.fillText(label, 86, h / 2);
      const tex = new THREE.CanvasTexture(canvas);
      tex.anisotropy = 4;
      const mat = new THREE.SpriteMaterial({ map: tex, transparent: true, depthTest: false });
      const sprite = new THREE.Sprite(mat);
      sprite.scale.set(11, 2.75, 1);
      return sprite;
    }

    // ---- Build the helix roadmap ----
    function buildRoadmap(roadmap) {
      disposeGroup(roadmapGroup);
      nodes = [];
      accentColor = new THREE.Color(roadmap.color);
      accentLight.color = accentColor;

      const ms = roadmap.milestones;
      const n = ms.length;
      const points = [];
      for (let i = 0; i < n; i++) points.push(helixPoint(i));

      // Energy ribbon following the helix.
      const curve = new THREE.CatmullRomCurve3(points, false, "catmullrom", 0.5);
      const tubeGeo = new THREE.TubeGeometry(curve, n * 28, 0.14, 12, false);
      const tubeMat = new THREE.MeshBasicMaterial({ color: accentColor, transparent: true, opacity: 0.5 });
      roadmapGroup.add(new THREE.Mesh(tubeGeo, tubeMat));

      // Stations.
      ms.forEach((m, i) => {
        const basePos = points[i];

        const geo = new THREE.IcosahedronGeometry(1.2, 1);
        const mat = new THREE.MeshStandardMaterial({
          color: accentColor, emissive: accentColor, emissiveIntensity: 0.55,
          metalness: 0.3, roughness: 0.25, flatShading: true,
        });
        const mesh = new THREE.Mesh(geo, mat);
        mesh.position.copy(basePos);
        mesh.userData.index = i;

        // Halo.
        const glowGeo = new THREE.IcosahedronGeometry(1.75, 1);
        const glowMat = new THREE.MeshBasicMaterial({ color: accentColor, transparent: true, opacity: 0.12, side: THREE.BackSide });
        const glow = new THREE.Mesh(glowGeo, glowMat);
        mesh.add(glow);

        // Orbit ring.
        const ringGeo = new THREE.TorusGeometry(2.1, 0.045, 10, 48);
        const ringMat = new THREE.MeshBasicMaterial({ color: accentColor, transparent: true, opacity: 0.4 });
        const ring = new THREE.Mesh(ringGeo, ringMat);
        ring.rotation.x = Math.PI / 2;
        mesh.add(ring);

        const label = makeLabel(m.title, i, roadmap.color);
        label.position.copy(basePos).add(new THREE.Vector3(0, 2.9, 0));
        roadmapGroup.add(label);

        roadmapGroup.add(mesh);
        nodes.push({ mesh, glow, ring, label, basePos, index: i });
      });
    }

    function disposeGroup(group) {
      for (let i = group.children.length - 1; i >= 0; i--) {
        const obj = group.children[i];
        obj.traverse((child) => {
          if (child.geometry) child.geometry.dispose();
          if (child.material) {
            const mats = Array.isArray(child.material) ? child.material : [child.material];
            mats.forEach((mm) => { if (mm.map) mm.map.dispose(); mm.dispose(); });
          }
        });
        group.remove(obj);
      }
    }

    // ---- Camera fly to a step ----
    function focusStep(index, { animate = true } = {}) {
      if (!currentRoadmap || index < 0 || index >= nodes.length) return;
      currentStep = index;
      const target = nodes[index].basePos.clone();

      // Sit outside the helix, tangent to the spiral, slightly above.
      const a = index * HELIX_TURN;
      const outward = new THREE.Vector3(Math.cos(a), 0, Math.sin(a)).multiplyScalar(11);
      const camPos = target.clone().add(outward).add(new THREE.Vector3(0, 4.5, 0));

      if (animate) {
        gsap.to(camera.position, { x: camPos.x, y: camPos.y, z: camPos.z, duration: 1.4, ease: "power3.inOut", onUpdate: () => controls.update() });
        gsap.to(controls.target, { x: target.x, y: target.y, z: target.z, duration: 1.4, ease: "power3.inOut" });
      } else {
        camera.position.copy(camPos);
        controls.target.copy(target);
        controls.update();
      }
      updatePanel(index);
      updateProgress();
      highlightNode(index);
      updateRail(index);
    }

    function highlightNode(index) {
      nodes.forEach((node, i) => {
        const focused = i === index;
        gsap.to(node.mesh.scale, { x: focused ? 1.5 : 1, y: focused ? 1.5 : 1, z: focused ? 1.5 : 1, duration: 0.6, ease: "back.out(2)" });
        gsap.to(node.mesh.material, { emissiveIntensity: focused ? 1.15 : 0.45, duration: 0.6 });
        gsap.to(node.glow.material, { opacity: focused ? 0.3 : 0.1, duration: 0.6 });
        gsap.to(node.ring.material, { opacity: focused ? 0.85 : 0.35, duration: 0.6 });
      });
    }

    // ---- Detail panel ----
    const panel = document.getElementById("panel");
    const panelIndex = document.getElementById("panelIndex");
    const panelTitle = document.getElementById("panelTitle");
    const panelLevel = document.getElementById("panelLevel");
    const panelDuration = document.getElementById("panelDuration");
    const panelSummary = document.getElementById("panelSummary");
    const listSkills = document.getElementById("listSkills");
    const listProjects = document.getElementById("listProjects");
    const listInterview = document.getElementById("listInterview");

    function fillList(ul, items) {
      ul.innerHTML = "";
      items.forEach((text) => {
        const li = document.createElement("li");
        li.textContent = text;
        ul.appendChild(li);
      });
    }

    function updatePanel(index) {
      const m = currentRoadmap.milestones[index];
      panelIndex.textContent = String(index + 1).padStart(2, "0") + " · " + currentRoadmap.title;
      panelTitle.textContent = m.title;
      panelLevel.textContent = m.level;
      panelDuration.textContent = m.duration;
      panelSummary.textContent = m.summary;
      fillList(listSkills, m.skills);
      fillList(listProjects, m.projects);
      fillList(listInterview, m.interview);
      panel.classList.add("is-open");
      setActiveTab("skills");
    }

    document.querySelectorAll(".tab").forEach((tab) => tab.addEventListener("click", () => setActiveTab(tab.dataset.tab)));
    function setActiveTab(name) {
      document.querySelectorAll(".tab").forEach((t) => t.classList.toggle("is-active", t.dataset.tab === name));
      document.querySelectorAll(".panel__list").forEach((ul) => ul.classList.toggle("is-hidden", ul.dataset.panel !== name));
    }
    document.getElementById("panelClose").addEventListener("click", () => panel.classList.remove("is-open"));

    // ---- Progress + rail ----
    const stepLabel = document.getElementById("stepLabel");
    const roleLabel = document.getElementById("roleLabel");
    const progressBar = document.getElementById("progressBar");
    const prevBtn = document.getElementById("prevBtn");
    const nextBtn = document.getElementById("nextBtn");
    const railSteps = document.getElementById("railSteps");

    function buildRail(roadmap) {
      railSteps.innerHTML = "";
      roadmap.milestones.forEach((m, i) => {
        const btn = document.createElement("button");
        btn.className = "rail-step";
        btn.innerHTML = `<span class="rail-step__num">${String(i + 1).padStart(2, "0")}</span><span class="rail-step__txt">${m.title}</span>`;
        btn.addEventListener("click", () => focusStep(i));
        railSteps.appendChild(btn);
      });
    }

    function updateRail(index) {
      [...railSteps.children].forEach((btn, i) => {
        btn.classList.toggle("is-active", i === index);
        btn.classList.toggle("is-done", i < index);
      });
    }

    function updateProgress() {
      const total = nodes.length;
      stepLabel.textContent = `Step ${currentStep + 1} / ${total}`;
      roleLabel.textContent = currentRoadmap.title;
      progressBar.style.width = `${((currentStep + 1) / total) * 100}%`;
      prevBtn.disabled = currentStep === 0;
      nextBtn.disabled = currentStep === total - 1;
    }

    prevBtn.addEventListener("click", () => focusStep(currentStep - 1));
    nextBtn.addEventListener("click", () => focusStep(currentStep + 1));

    window.addEventListener("keydown", (e) => {
      if (e.key === "ArrowRight" || e.key === "ArrowDown") focusStep(currentStep + 1);
      if (e.key === "ArrowLeft" || e.key === "ArrowUp") focusStep(currentStep - 1);
    });

    // ---- Wheel paging (debounced) ----
    let wheelLock = false;
    window.addEventListener("wheel", (e) => {
      // Let the panel / rail scroll their own content without paging steps.
      if (e.target.closest && e.target.closest("#panel, .rail")) return;
      if (wheelLock || Math.abs(e.deltaY) < 12) return;
      wheelLock = true;
      focusStep(currentStep + (e.deltaY > 0 ? 1 : -1));
      setTimeout(() => { wheelLock = false; }, 650);
    }, { passive: true });

    // ---- Click a station ----
    renderer.domElement.addEventListener("pointerdown", (e) => {
      pointer.x = (e.clientX / window.innerWidth) * 2 - 1;
      pointer.y = -(e.clientY / window.innerHeight) * 2 + 1;
      raycaster.setFromCamera(pointer, camera);
      const hits = raycaster.intersectObjects(nodes.map((n) => n.mesh), false);
      if (hits.length) focusStep(hits[0].object.userData.index);
    });

    // ---- Role selector ----
    const roleNav = document.getElementById("roleNav");

    function applyAccent(hex) { document.documentElement.style.setProperty("--accent", hex); }

    async function init() {
      let data;
      try {
        const res = await fetch("/api/roadmaps");
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        data = await res.json();
      } catch (err) {
        showError("Couldn't reach the roadmap service. Is the backend running?");
        return;
      }

      data.roles.forEach((role, i) => {
        const chip = document.createElement("button");
        chip.className = "role-chip";
        chip.style.setProperty("--chip", role.color);
        chip.innerHTML = `<span class="role-chip__icon">${role.icon}</span>${role.title}`;
        chip.addEventListener("click", () => selectRole(role.id, chip));
        roleNav.appendChild(chip);
        if (i === 0) chip.dataset.first = "true";
      });

      const firstChip = roleNav.querySelector('[data-first="true"]');
      await selectRole(data.roles[0].id, firstChip);
      boot.classList.add("is-hidden");
    }

    async function selectRole(roleId, chipEl) {
      document.querySelectorAll(".role-chip").forEach((c) => c.classList.remove("is-active"));
      if (chipEl) chipEl.classList.add("is-active");

      let roadmap;
      try {
        const res = await fetch(`/api/roadmap/${roleId}`);
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        roadmap = await res.json();
      } catch (err) {
        showError("Couldn't load that roadmap. Please try again.");
        return;
      }

      currentRoadmap = roadmap;
      applyAccent(roadmap.color);
      const dot = document.querySelector(".brand__dot");
      dot.style.background = roadmap.color;
      dot.style.boxShadow = `0 0 16px ${roadmap.color}`;

      buildRoadmap(roadmap);
      buildRail(roadmap);
      currentStep = 0;
      focusStep(0, { animate: false });
      gsap.fromTo(roadmapGroup.scale, { x: 0.6, y: 0.6, z: 0.6 }, { x: 1, y: 1, z: 1, duration: 0.9, ease: "power2.out" });
    }

    function showError(message) {
      boot.classList.add("is-hidden");
      let toast = document.querySelector(".toast");
      if (!toast) { toast = document.createElement("div"); toast.className = "toast"; document.body.appendChild(toast); }
      toast.textContent = message;
    }

    // ---- Hint auto-hide ----
    const hint = document.getElementById("hint");
    const hintTimer = setTimeout(() => hint.classList.add("is-hidden"), 6500);
    renderer.domElement.addEventListener("pointerdown", () => { clearTimeout(hintTimer); hint.classList.add("is-hidden"); });

    // ---- Resize ----
    window.addEventListener("resize", () => {
      camera.aspect = window.innerWidth / window.innerHeight;
      camera.updateProjectionMatrix();
      renderer.setSize(window.innerWidth, window.innerHeight);
      renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    });

    // ---- Render loop ----
    const clock = new THREE.Clock();
    function animate() {
      requestAnimationFrame(animate);
      const t = clock.getElapsedTime();
      nodes.forEach((node, i) => {
        node.mesh.rotation.y = t * 0.4 + i;
        node.mesh.rotation.x = Math.sin(t * 0.5 + i) * 0.2;
        node.mesh.position.y = node.basePos.y + Math.sin(t * 1.2 + i) * 0.22;
        node.ring.rotation.z = t * 0.5 + i;
        node.label.position.y = node.basePos.y + 2.9 + Math.sin(t * 1.2 + i) * 0.22;
      });
      stars.rotation.y = t * 0.01;
      accentLight.position.set(Math.cos(t * 0.3) * 6, nodes[currentStep] ? nodes[currentStep].basePos.y + 6 : 12, Math.sin(t * 0.3) * 6);
      controls.update();
      renderer.render(scene, camera);
    }

    animate();
    init();
  </script>
</body>
</html>
"""


if __name__ == "__main__":
    app.run(debug=True, port=int(os.environ.get("PORT", 5000)))
