# 🚗 CarAI — Generative & Agentic Intelligence Platform

A full-stack AI web application that demonstrates both **Generative AI** (car image generation) and **Agentic AI** (autonomous car research agent) — containerized with Docker and ready to deploy.

---

## 🧠 AI Concepts Demonstrated

| Feature | AI Type | Description |
|---|---|---|
| 🎨 **AI Chatbot** | **Generative AI** | Generates photorealistic car images from text prompts using Pollinations AI |
| 🤖 **Personal Agent** | **Agentic AI** | Uses Claude with web search tools to autonomously research any car in real time |

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────┐
│                  Browser                    │
│         (HTML + CSS + Vanilla JS)           │
└──────────────┬──────────────────────────────┘
               │ HTTP
┌──────────────▼──────────────────────────────┐
│         Frontend (Nginx)  :3000             │
└──────────────┬──────────────────────────────┘
               │
┌──────────────▼──────────────────────────────┐
│         Backend (FastAPI) :8000             │
│                                             │
│  /generate-image ──► Pollinations AI        │
│  /car-agent      ──► Claude + Web Search    │
└─────────────────────────────────────────────┘
```

---

## 🗂️ Project Structure

```
car-ai-project/
├── frontend/
│   ├── index.html          # Single-page UI
│   ├── nginx.conf          # Nginx config
│   └── Dockerfile
├── backend/
│   ├── main.py             # FastAPI app
│   ├── requirements.txt
│   └── Dockerfile
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

---

## ⚙️ Tech Stack

- **Frontend**: HTML5, CSS3, Vanilla JS, Nginx
- **Backend**: Python 3.11, FastAPI, Uvicorn
- **Generative AI**: Pollinations AI (free, no key needed)
- **Agentic AI**: Anthropic Claude (`claude-sonnet-4`) with Web Search Tool
- **Containerization**: Docker + Docker Compose

---

## 🚀 Quick Start

### Prerequisites
- [Docker](https://docs.docker.com/get-docker/) & Docker Compose
- An [Anthropic API Key](https://console.anthropic.com/)

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/car-ai-project.git
cd car-ai-project
```

### 2. Set up environment
```bash
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
```

### 3. Run with Docker
```bash
docker-compose up --build
```

### 4. Open in browser
| Service | URL |
|---|---|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000 |
| API Docs | http://localhost:8000/docs |

---

## 🔑 Environment Variables

| Variable | Required | Description |
|---|---|---|
| `ANTHROPIC_API_KEY` | ✅ Yes | Your Anthropic API key from console.anthropic.com |

---

## 📡 API Endpoints

### `POST /generate-image`
Generate a car image from a text prompt.
```json
Request: { "prompt": "Red Ferrari on a mountain road at sunset" }
Response: { "image_base64": "...", "content_type": "image/jpeg", "prompt_used": "..." }
```

### `POST /car-agent`
Run the autonomous agent to research a car.
```json
Request: { "car_name": "Toyota Supra 2024" }
Response: { "result": "Detailed car information...", "car": "Toyota Supra 2024" }
```

### `GET /health`
Health check endpoint.
```json
Response: { "status": "ok" }
```

---

## 🛑 Stopping the App

```bash
docker-compose down
```

---

## 🧑‍💻 Local Development (without Docker)

```bash
# Backend
cd backend
pip install -r requirements.txt
ANTHROPIC_API_KEY=your_key uvicorn main:app --reload --port 8000

# Frontend — just open frontend/index.html in your browser
```

---

## 📸 Features

- ✅ **Two AI Modes** — Image Generation & Autonomous Research Agent
- ✅ **Real-time web search** — Agent fetches live car data
- ✅ **Quick-fill chips** — Pre-built prompts for fast demo
- ✅ **Fully Dockerized** — One command to run everything
- ✅ **Responsive UI** — Works on desktop & mobile
- ✅ **REST API** — FastAPI with auto-generated docs at `/docs`

---

## 📄 License

MIT License — feel free to use, modify, and distribute.
