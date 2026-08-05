#  WeatherOps

A full-stack weather forecast application built to demonstrate a complete, production-style DevOps pipeline — from React frontend to Flask API, containerized with Docker, automated with GitHub Actions, and deployed free on Render.

> **Project goal:** This app is intentionally simple in *features*. The real goal is demonstrating the full pipeline: **Frontend → Backend API → Weather API → Docker → Docker Compose → CI/CD → Deployment.**

**Live Demo:** [https://weather-ops-frontend.onrender.com](https://weather-ops-frontend.onrender.com)

**Backend API:**
[https://weatherops-backend-kv8k.onrender.com](https://weatherops-backend-kv8k.onrender.com)

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Screenshots](#screenshots)
- [Folder Structure](#folder-structure)
- [Local Installation](#local-installation)
- [Docker Setup](#docker-setup)
- [CI/CD Pipeline](#cicd-pipeline)
- [Deployment](#deployment)
- [Environment Variables](#environment-variables)
- [Future Improvements](#future-improvements)

---

## Overview

WeatherOps is a minimal, dashboard-style weather app where a user searches for a city and gets current weather conditions — temperature, humidity, wind speed, and condition — pulled live from the OpenWeatherMap API.

Beyond the app itself, this repo is a **hands-on DevOps learning project** covering:

- Building a REST API with Flask
- Building a React (Vite) frontend consuming that API via Axios
- Multi-stage Docker builds for both services
- Orchestrating multiple containers with Docker Compose
- Reverse-proxying with Nginx
- Automating builds and validation with GitHub Actions
- Deploying to a free, production-style host (Render)

---

## Features

- Search current weather by city name
- Temperature, humidity, wind speed, and condition display
- Live weather icons from OpenWeatherMap
- Country display alongside city name
- Loading state while fetching data
- Friendly error handling (invalid city, network failure, server error)
- Fully responsive, mobile-friendly layout
- `/api/health` endpoint for uptime/monitoring checks
- Clean, minimal UI with a green/white theme, rounded cards, and soft shadows

---

## Tech Stack

**Frontend**
- React
- Vite
- React Router
- Axios

**Backend**
- Python
- Flask
- Flask-CORS
- Gunicorn (production WSGI server)

**Weather Data**
- OpenWeatherMap Free API

**DevOps**
- Docker (multi-stage builds)
- Docker Compose
- Nginx (reverse proxy)
- GitHub Actions (CI/CD)
- Render (free-tier deployment)

---

## Screenshots

### Home

![Home](docs/Home.png)

### Search Result

![Search Result](docs/search.png)

### Error State

![Error State](docs/Error.png)

---

## Folder Structure

```
weather-ops/
│
├── frontend/                  # React + Vite app
│   ├── src/
│   │   ├── components/        # Navbar, SearchBar, WeatherCard, Footer, Loader, ErrorMessage
│   │   ├── pages/              # Home.jsx
│   │   ├── services/           # api.js — Axios client
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── Dockerfile
│   ├── nginx.conf.template
│   ├── package.json
│   └── .env.example
│
├── backend/                   # Flask REST API
│   ├── app.py
│   ├── routes/
│   │   └── weather.py          # /api/weather and /api/health
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
│
├── .github/
│   └── workflows/
│       └── ci-cd.yml           # GitHub Actions pipeline
│
├── docker-compose.yml
├── .gitignore
└── README.md
```

---

## Local Installation

### Prerequisites
- [Node.js](https://nodejs.org/) v20+
- [Python](https://www.python.org/) 3.12+
- A free [OpenWeatherMap API key](https://openweathermap.org/api)

### 1. Clone the repo
```bash
git clone https://github.com/diyabhattacharjee-git/weather-ops.git
cd weather-ops
```

### 2. Backend setup
```bash
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

pip install -r requirements.txt
copy .env.example .env       # Windows
# cp .env.example .env       # macOS/Linux
```
Edit `.env` and add your real `OPENWEATHER_API_KEY`.

Run it:
```bash
python app.py
```
API available at `http://localhost:5000`.

### 3. Frontend setup
In a new terminal:
```bash
cd frontend
npm install
copy .env.example .env       # Windows
# cp .env.example .env       # macOS/Linux
npm run dev
```
App available at `http://localhost:5173`.

---

## Docker Setup

Run the entire stack — frontend, backend, and Nginx reverse proxy — with one command.

### Prerequisites
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running

### 1. Set environment variables
Make sure `backend/.env` exists with your real API key (see above).

### 2. Build and run
```bash
docker compose up --build
```

### 3. Access the app
- Frontend (via Nginx): [http://localhost:8080](http://localhost:8080)
- Backend directly: [http://localhost:5000/api/health](http://localhost:5000/api/health)

### 4. Stop everything
```bash
docker compose down
```

---

## CI/CD Pipeline

Every push to `main` triggers `.github/workflows/ci-cd.yml`, which runs four jobs:

1. **Backend build** — installs dependencies, verifies the Flask app imports cleanly
2. **Frontend build** — installs dependencies, runs a production `npm run build`
3. **Docker build** — builds both the backend and frontend Docker images
4. **Docker Compose verify** — spins up the full stack in CI and hits `/api/health` and the frontend root to confirm everything actually starts and responds

This catches broken builds *before* they reach deployment. View pipeline runs under the repo's **Actions** tab.

---

## Deployment

Deployed for free on **[Render](https://render.com)** as two separate Docker web services:

| Service | Type | Purpose |
|---|---|---|
| `weatherops-backend` | Web Service (Docker) | Flask API |
| `weatherops-frontend` | Web Service (Docker) | Nginx-served React build, proxying `/api/*` to the backend |

**Steps summary:**
1. Push code to GitHub
2. Create a Render account (no credit card required)
3. Deploy `backend/` as a Web Service with the `OPENWEATHER_API_KEY` environment variable set
4. Deploy `frontend/` as a Web Service with `BACKEND_URL` and `BACKEND_HOST` environment variables pointing at the deployed backend
5. Set `FRONTEND_ORIGIN` on the backend to lock CORS to the deployed frontend's domain
6. Render auto-redeploys on every push to `main`

> **Note:** Render's free tier spins services down after 15 minutes of inactivity, causing a 30–60 second cold start on the next request. This is a known, expected limitation of free hosting — not a bug.

---

## Environment Variables

**`backend/.env`**
```
OPENWEATHER_API_KEY=your_api_key_here
FLASK_ENV=production
PORT=5000
FRONTEND_ORIGIN=https://weather-ops-frontend.onrender.com
```

**`frontend/.env`** (local dev only)
```
VITE_API_BASE_URL=http://localhost:5000
```

**Render frontend service environment variables**
```
BACKEND_URL=https://weatherops-backend-kv8k.onrender.com
BACKEND_HOST=weatherops-backend-kv8k.onrender.com
```

Never commit real `.env` files — only `.env.example` templates are tracked in Git.

---

## Future Improvements

- [ ] 5-day forecast view
- [ ] Geolocation-based "weather near me"
- [ ] Search history / recently searched cities
- [ ] Unit toggle (°C / °F)
- [ ] Automated tests (pytest for backend, Vitest/RTL for frontend) added to CI
- [ ] Auto-push built Docker images to a registry (Docker Hub / GHCR) from GitHub Actions
- [ ] Custom domain
- [ ] Uptime monitoring / alerting on the `/api/health` endpoint

---

---

