# 🤖 AI Blog Generator API

A professional, production-ready Python backend that automatically generates blog articles with AI-powered text and images. Designed for automated content workflows with support for **Groq** and **OpenAI**.

## ✨ Features

- **Automated Generation**: Periodically discovers new topics based on a "Base Theme" and generates full articles.
- **Rich Formatting**: Generates high-quality content in **Markdown** (including bold text, tables, and lists).
- **Image Generation**: Integrates with **Pollinations API** to create stunning visuals for every post.
- **Dual LLM Support**: Support for both Groq (for speed) and OpenAI (for quality).
- **File-based Storage**: No database required! Uses JSON and Markdown files for maximum portability.
- **Internal Linking Awareness**: The AI is aware of previous articles to avoid duplicates and can reference them.
- **Docker Ready**: Fully containerized with persistence for your articles.

## 🚀 Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/blog-generator-api.git
cd blog-generator-api
```

### 2. Configure Environment
Copy the example environment file and add your API keys:
```bash
cp .env.example .env
```
Edit `.env` and set your `GROQ_API_KEY` or `OPENAI_API_KEY`.

### 3. Run with Docker
```bash
docker-compose up -d
```
The API will be available at `http://localhost:8000`.

## 🛠 API Endpoints

- `GET /articles`: List all generated blog posts.
- `GET /articles/{id}`: Retrieve a specific article.
- `POST /articles/generate`: Manually trigger a new article generation.
- `GET /config`: View current blog settings.
- `GET /docs`: Interactive Swagger documentation.

## 📦 Project Structure

```text
├── app/
│   ├── api/          # Pydantic schemas & routes
│   ├── core/         # Config & Storage logic
│   ├── services/      # LLM, Image & Scheduler logic
│   └── main.py       # FastAPI Entrypoint
├── storage/          # Generated JSON articles (persist with Docker)
├── Dockerfile        # Container config
└── docker-compose.yml
```

## 📝 License
MIT
