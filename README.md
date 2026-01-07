# ScentAI Backend - Python FastAPI

AI-powered perfume recommendation system built with Python 3.11 and FastAPI, with full Docker support.

## Features

- 🤖 AI-powered recommendations using OpenAI GPT-4
- 🔄 Pluggable AI architecture (easy to switch to local models)
- 💬 Conversational interface with history support
- 🌐 RESTful API with CORS support
- 🐳 Full Docker support with Docker Compose
- ⚡ Fast and async with FastAPI
- 📦 Clean architecture with separation of concerns
- 🏥 Health checks and monitoring
- 📝 Automatic API documentation (Swagger/OpenAPI)

## Prerequisites

### For Local Development:
- Python 3.11+
- pip
- OpenAI API key (or local AI model like Ollama)

### For Docker:
- Docker 20.10+
- Docker Compose 2.0+
- OpenAI API key

## Quick Start with Docker

1. **Clone/Extract the project**

2. **Create .env file from example**
   ```bash
   cp .env.example .env
   ```

3. **Edit .env and add your OpenAI API key**
   ```bash
   nano .env  # or use any text editor
   # Set: OPENAI_API_KEY=your-actual-api-key
   ```

4. **Build and run with Docker Compose**
   ```bash
   docker-compose up -d
   ```

5. **Check if it's running**
   ```bash
   curl http://localhost:8080/api/health
   ```

6. **View logs**
   ```bash
   docker-compose logs -f
   ```

7. **Access API documentation**
   Open browser: http://localhost:8080/docs

8. **Stop the service**
   ```bash
   docker-compose down
   ```

## Local Development (without Docker)

1. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Create .env file**
   ```bash
   cp .env.example .env
   # Edit .env and add your OPENAI_API_KEY
   ```

4. **Run the application**
   ```bash
   # Development mode with auto-reload
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8080
   
   # Or using Python directly
   python -m app.main
   ```

5. **Test the API**
   ```bash
   curl http://localhost:8080/api/health
   ```

6. **Access API documentation**
   - Swagger UI: http://localhost:8080/docs
   - ReDoc: http://localhost:8080/redoc

## API Endpoints

### Root
```
GET /
```

Response:
```json
{
  "message": "Welcome to ScentAI API",
  "version": "1.0.0",
  "docs": "/docs"
}
```

### Health Check
```
GET /api/health
GET /api/recommendations/health
```

Response:
```json
{
  "status": "UP",
  "service": "ScentAI Recommendation Service",
  "version": "1.0.0"
}
```

### Chat with AI
```
POST /api/recommendations/chat
Content-Type: application/json

{
  "message": "I need a fresh summer scent",
  "conversationHistory": []
}
```

Response:
```json
{
  "response": "I'd recommend trying some aquatic fragrances...",
  "recommendations": [
    {
      "name": "Acqua di Gio",
      "brand": "Giorgio Armani",
      "notes": "Marine, Citrus, Rosemary",
      "price": 98.0,
      "matchScore": 0.85,
      "description": "A fresh aquatic fragrance for summer"
    }
  ]
}
```

## Configuration

### Environment Variables

Create a `.env` file with the following variables:

- `OPENAI_API_KEY` - Your OpenAI API key (required)
- `AI_PROVIDER` - AI provider to use (default: `openai`, options: `openai`, `local`)
- `OPENAI_MODEL` - OpenAI model to use (default: `gpt-4`)
- `CORS_ORIGINS` - Allowed CORS origins (comma-separated)
- `HOST` - Server host (default: `0.0.0.0`)
- `PORT` - Server port (default: `8080`)
- `DEBUG` - Debug mode (default: `False`)

### Switch to Local AI Model

1. Install Ollama: https://ollama.ai
2. Pull a model: `ollama pull llama2`
3. Update `.env`:
   ```
   AI_PROVIDER=local
   LOCAL_AI_URL=http://localhost:11434/api/generate
   LOCAL_AI_MODEL=llama2
   ```

## Project Structure

```
scentai-backend-python/
├── app/
│   ├── __init__.py
│   ├── main.py                    # FastAPI application entry point
│   ├── config/
│   │   └── settings.py            # Configuration management
│   ├── models/
│   │   └── schemas.py             # Pydantic models
│   ├── api/
│   │   └── routes/
│   │       └── recommendations.py # API endpoints
│   ├── services/
│   │   ├── recommendation_service.py
│   │   └── ai/
│   │       ├── ai_provider.py     # AI provider interface
│   │       ├── openai_provider.py # OpenAI implementation
│   │       └── local_provider.py  # Local AI implementation
│   └── repositories/
│       └── perfume_repository.py  # Data access layer
├── tests/
│   └── test_api.py                # API tests
├── requirements.txt               # Python dependencies
├── Dockerfile                     # Docker configuration
├── docker-compose.yml             # Docker Compose configuration
├── .env.example                   # Environment variables template
└── README.md                      # This file
```

## Running Tests

```bash
# Install test dependencies
pip install pytest pytest-asyncio httpx

# Run tests
pytest

# Run tests with coverage
pytest --cov=app tests/
```

## Docker Commands

### Build the Docker image
```bash
docker build -t scentai-backend-python .
```

### Run the container manually
```bash
docker run -d \
  -p 8080:8080 \
  -e OPENAI_API_KEY=your-key \
  --name scentai \
  scentai-backend-python
```

### Check container status
```bash
docker ps
docker logs scentai
```

### Stop and remove container
```bash
docker stop scentai
docker rm scentai
```

## Development

### Code Style
```bash
# Install development dependencies
pip install black flake8 mypy

# Format code
black app/

# Lint code
flake8 app/

# Type checking
mypy app/
```

## Technologies

- Python 3.11
- FastAPI 0.109.0 - Modern, fast web framework
- Uvicorn - ASGI server
- Pydantic - Data validation using Python type hints
- httpx - Async HTTP client
- OpenAI API - AI-powered recommendations
- Docker - Containerization

## API Documentation

FastAPI automatically generates interactive API documentation:

- **Swagger UI**: http://localhost:8080/docs
- **ReDoc**: http://localhost:8080/redoc
- **OpenAPI JSON**: http://localhost:8080/openapi.json

## License

MIT
