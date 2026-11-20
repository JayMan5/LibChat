# LibraryChat — AI-Powered Academic Library Chatbot

Production-ready conversational AI system for academic libraries powered by Retrieval-Augmented Generation (RAG).

**Transform your library into an intelligent service with 24/7 chatbot support for:**
- Catalog searches and book information
- Borrowing policies and loan management
- Database access and research support
- Study space reservations
- Reference desk services
- General library inquiries

## Screenshots

| Login Screen | Dashboard |
|:---:|:---:|
| ![Login Screen](docs/images/login-screen.png) | ![Dashboard](docs/images/dashboard.png) |

## Features

✅ **Knowledge Grounding**: All answers sourced from official library documents and policies  
✅ **Guided Menu**: Quick access to common library services (Browse Catalog, Loan Status, Research Databases, etc.)  
✅ **Web Scraping**: Automatically index your library website  
✅ **Dual Interfaces**: FastAPI REST API + Beautiful Streamlit UI  
✅ **Confidence Scoring**: Know when the chatbot is uncertain  
✅ **Prompt Injection Protection**: Hardened security against malicious inputs  
✅ **Modular Architecture**: Easy to customize for your library  
✅ **Data-Driven**: Makes informed decisions based on your knowledge base

## Quick Start

### 1. Setup

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
```

### 2. Configure

Create `.env` file:

```
OPENAI_API_KEY=sk-your-key-here
LIBRARY_WEB_URL=https://library.youruni.edu/
CHUNK_SIZE_TOKENS=900
SIMILARITY_THRESHOLD=0.5
```

### 3. Run

**Start API Server:**
```bash
python chat.py --serve
```

**Start Streamlit UI (separate terminal):**
```bash
streamlit run streamlit_app.py
```

Open http://localhost:8501

## Knowledge Sources

### Option A: Web Scraping (Recommended)
Set `LIBRARY_WEB_URL` in `.env`. On startup, the system will:
- Crawl your library website (up to 50 pages max)
- Extract text content automatically
- Build a searchable knowledge index
- Respect rate limiting (0.5s between requests)

### Option B: Manual Document Upload
1. Use Streamlit sidebar to upload `.txt` or `.md` files
2. System automatically reindexes
3. Perfect for policies, guides, FAQs

### Option C: Local Folder
Place `.txt` files in the `data/` folder before startup.

## Default Menu Options

The chatbot comes with 5 guided menu options (customize in `services/qa_service.py`):

1. **📖 Browse Catalog** - Help with searching books, call numbers, collections
2. **📋 Loan Status** - Check loans, due dates, renewals
3. **🔍 Research Databases** - Database access, authentication, features
4. **🏫 Study Spaces** - Room reservations, hours, capacity
5. **👥 Library Services** - Reference desk, consultations, workshops

## API Endpoints

### GET `/health`
Health check - verify server is running.

**Response:**
```json
{"status": "ok"}
```

### GET `/api/menu`
Fetch available guided menu options.

**Response:**
```json
{
  "menu": ["Browse Catalog", "Loan Status", "Research Databases", "Study Spaces", "Library Services"]
}
```

### POST `/api/chat`
Submit a question or select a guided option.

**Request (Guided Menu):**
```json
{
  "mode": "guided",
  "option": "Browse Catalog"
}
```

**Request (Free-form Question):**
```json
{
  "mode": "ask",
  "question": "What are your library hours on weekends?"
}
```

**Response:**
```json
{
  "answer": "The library is open Saturday 9AM-6PM and Sunday 12PM-5PM.",
  "confidence": 0.92,
  "source_documents": ["hours_policy.txt"]
}
```

### POST `/api/reload`
Manually trigger knowledge base reindexing.

**Response:**
```json
{
  "status": "success",
  "message": "Knowledge base reloaded successfully"
}
```

## Architecture

```
app/main.py              → FastAPI entrypoint with CORS
routes/api.py            → REST endpoints for chat, menu, reload
services/qa_service.py   → Business logic, guided menu, RAG orchestration
rag/pipeline.py          → Document ingestion, embedding, retrieval, LLM
rag/web_scraper.py       → Library website crawling
config/settings.py       → Environment-based configuration
models/schemas.py        → Pydantic request/response models
utils/sanitizer.py       → Input validation, prompt injection detection
streamlit_app.py         → Beautiful Copilot-style chat UI
```

## Configuration

**Environment Variables:**
```
OPENAI_API_KEY              # Your OpenAI API key (required)
LIBRARY_WEB_URL             # Library website URL for web scraping (optional)
EMBEDDING_MODEL             # Sentence transformer model (default: multilingual-MiniLM-L12-v2)
CHUNK_SIZE_TOKENS           # Document chunk size in tokens (default: 900)
CHUNK_OVERLAP_TOKENS        # Overlap between chunks (default: 200)
CHUNK_OVERLAP_TOKENS        # Chunk overlap (default: 200)
SIMILARITY_THRESHOLD        # Confidence cutoff (default: 0.5)
TOP_K                       # Top documents to retrieve (default: 3)
```

## Security

- **Input Sanitization**: URLs and control characters removed
- **Prompt Injection Detection**: Detects and blocks common injection patterns
- **Document Cleaning**: Removes embedded instructions before LLM processing
- **Strict Grounding**: System prompt enforces knowledge-base-only responses

## Troubleshooting

**"I do not have that information"**
→ Your knowledge base doesn't contain relevant content or confidence is below threshold (0.5).

**Web scraping too slow**
→ Reduce number of pages or check `rag/web_scraper.py` delay settings.
