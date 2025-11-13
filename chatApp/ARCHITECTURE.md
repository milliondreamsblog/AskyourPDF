# System Architecture

## Overview

The PDF Chat App is a full-stack application that enables users to upload PDF documents and interact with their content through natural language queries using RAG (Retrieval Augmented Generation).

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                          │
│                    (React + Vite Frontend)                      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │ PDF Upload   │  │ Chat Widget  │  │  Message     │         │
│  │  Component   │  │              │  │   Display    │         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
└────────────────────────┬────────────────────────────────────────┘
                         │ HTTP/REST API
                         │ (port 3000 → 8000)
┌────────────────────────▼────────────────────────────────────────┐
│                    BACKEND API LAYER                            │
│                      (FastAPI)                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  API Endpoints                                           │  │
│  │  • POST /upload    - Upload PDF                         │  │
│  │  • POST /query     - Ask question                       │  │
│  │  • DELETE /docs    - Clear documents                    │  │
│  │  • GET /health     - Health check                       │  │
│  └──────────────────────────────────────────────────────────┘  │
└────────────┬─────────────────────────┬──────────────────────────┘
             │                         │
    ┌────────▼────────┐       ┌───────▼────────┐
    │  PDF Processor  │       │   RAG Engine   │
    │   (Python)      │       │    (Python)    │
    └────────┬────────┘       └───────┬────────┘
             │                         │
    ┌────────▼────────┐       ┌───────▼────────┐
    │  Text Extract   │       │  Vector Store  │
    │  • PyPDF2       │       │   (ChromaDB)   │
    │  • OCR (Tess.)  │       │                │
    │  • pdf2image    │       │  Embeddings    │
    └─────────────────┘       │ (SentenceTransf)│
                              └───────┬────────┘
                                      │
                              ┌───────▼────────┐
                              │   LLM Layer    │
                              │                │
                              │ • Ollama (Local)│
                              │ • HuggingFace  │
                              │ • Template     │
                              └────────────────┘
```

## Data Flow

### 1. PDF Upload Flow

```
User selects PDF
    ↓
Frontend sends to /upload endpoint
    ↓
Backend saves file temporarily
    ↓
PDFProcessor.process_pdf()
    ├─→ Extract text with PyPDF2
    ├─→ If text < 100 chars, use OCR
    │   ├─→ Convert PDF to images (pdf2image)
    │   └─→ Extract text (Tesseract OCR)
    └─→ Return extracted text
    ↓
RAGEngine.add_document()
    ├─→ Split text into chunks (500 words, 50 overlap)
    ├─→ Generate embeddings for each chunk
    │   (SentenceTransformer: all-MiniLM-L6-v2)
    ├─→ Store in ChromaDB vector database
    └─→ Return document ID
    ↓
Response sent to frontend
    ↓
Display success message with preview
```

### 2. Query Flow

```
User types question
    ↓
Frontend sends to /query endpoint
    ↓
RAGEngine.query()
    ├─→ Generate query embedding
    ├─→ Semantic search in ChromaDB
    ├─→ Retrieve top 3 relevant chunks
    └─→ Combine chunks as context
    ↓
RAGEngine.generate_answer()
    ├─→ If Ollama available:
    │   └─→ POST to localhost:11434/api/generate
    ├─→ Elif HuggingFace token:
    │   └─→ POST to HF API
    └─→ Else: Template-based response
    ↓
Return answer + sources
    ↓
Frontend displays in chat
```

## Component Details

### Frontend (React)

**Technology Stack:**
- React 18 (UI library)
- Vite (build tool, dev server)
- Axios (HTTP client)
- Pure CSS (styling)

**Key Components:**
- `App.jsx`: Main component with state management
- File upload with validation
- Chat interface with message history
- Real-time typing indicators
- Responsive design

### Backend (Python)

**Technology Stack:**
- FastAPI (web framework)
- Uvicorn (ASGI server)
- Pydantic (data validation)

**Key Modules:**

1. **main.py** - API Layer
   - RESTful endpoints
   - CORS middleware
   - Error handling
   - Request/response models

2. **pdf_processor.py** - Document Processing
   - PyPDF2: Direct text extraction
   - pdf2image: Convert PDF pages to images
   - Pytesseract: OCR for image-based PDFs
   - Hybrid approach (try text first, fallback to OCR)

3. **rag_engine.py** - RAG Implementation
   - ChromaDB: Vector database
   - SentenceTransformer: Generate embeddings
   - Chunking strategy: 500 words with 50-word overlap
   - Semantic search: Cosine similarity
   - LLM integration: Ollama/HuggingFace/Template

## Data Storage

### Vector Database (ChromaDB)

```
Collection: pdf_documents

Document Structure:
{
  "id": "doc_0_chunk_5",
  "embedding": [0.123, -0.456, ...],  // 384 dimensions
  "document": "chunk text content...",
  "metadata": {
    "filename": "example.pdf",
    "chunk_id": 5
  }
}
```

### File Storage

```
backend/
├── uploads/          # Temporary PDF storage
└── chroma_db/        # Persistent vector DB
    ├── chroma.sqlite3
    └── [parquet files]
```

## LLM Integration Options

### Option 1: Ollama (Recommended)

**Pros:**
- Runs locally (privacy)
- No API costs
- Fast responses
- No rate limits

**Models:**
- llama2 (7B params, 4GB)
- mistral (7B params, 4GB)
- phi (2.7B params, 1.6GB)

**Setup:**
```bash
ollama pull llama2
ollama serve
```

### Option 2: HuggingFace API

**Pros:**
- No local resources needed
- Access to many models
- Free tier available

**Setup:**
```python
HF_API_TOKEN=your_token
HF_MODEL=mistralai/Mistral-7B-Instruct-v0.1
```

### Option 3: Template Fallback

**Pros:**
- Always works
- No dependencies
- Instant responses

**Cons:**
- Not intelligent
- Keyword-based only

## Scaling Considerations

### Current Architecture (Single Machine)

Good for:
- Demo/prototype
- Personal use
- Small teams (<10 users)
- Documents: <100 PDFs

### To Scale:

1. **Database**: Replace ChromaDB with Pinecone/Weaviate
2. **Storage**: Use S3/GCS for PDF files
3. **LLM**: Use hosted LLM API (OpenAI, Anthropic)
4. **Backend**: Deploy multiple instances with load balancer
5. **Caching**: Add Redis for query caching
6. **Queue**: Add Celery for async PDF processing

## Security Considerations

### Current Implementation

- ⚠️ No authentication/authorization
- ⚠️ No file size limits enforced
- ⚠️ No input sanitization
- ⚠️ All users share same vector store

### Production Recommendations

1. Add user authentication (JWT)
2. Implement file size limits
3. Validate PDF files (magic bytes)
4. Separate vector stores per user
5. Rate limiting on API endpoints
6. HTTPS/TLS encryption
7. Input sanitization for queries
8. Virus scanning for uploads

## Performance Metrics

### Expected Performance

**PDF Processing:**
- Text-based PDF (50 pages): 5-10 seconds
- Image-based PDF (50 pages): 60-120 seconds
- Mixed content: 30-60 seconds

**Query Response:**
- Ollama (llama2): 3-5 seconds
- Ollama (phi): 1-2 seconds
- HuggingFace API: 5-10 seconds
- Template: <1 second

**Vector Search:**
- Query embedding: ~100ms
- Similarity search (1000 chunks): ~50ms
- Total retrieval: ~150ms

## Error Handling

### Backend

```python
try:
    # Process PDF
except FileNotFoundError:
    return 404 "File not found"
except Exception as e:
    log.error(f"Error: {e}")
    return 500 "Internal server error"
```

### Frontend

```javascript
try {
  // API call
} catch (error) {
  if (error.response) {
    // Server error
    alert(error.response.data.detail)
  } else {
    // Network error
    alert("Connection failed")
  }
}
```

## Testing Strategy

### Backend Tests

```bash
cd backend
python test_api.py
```

Tests:
- Health endpoint
- PDF upload
- Query processing
- Document clearing

### Frontend Tests

Manual testing:
1. Upload various PDF types
2. Test query variations
3. Test error scenarios
4. Test responsive design

### Integration Tests

1. Start all services
2. Upload sample PDF
3. Run query tests
4. Verify responses
5. Check logs

## Monitoring

### Logs

```bash
# Backend logs
cd backend
python main.py 2>&1 | tee app.log

# Check logs
tail -f app.log
```

### Health Checks

```bash
# Backend health
curl http://localhost:8000/health

# Ollama health
curl http://localhost:11434/api/tags
```

## Deployment

### Development

```bash
# Use start script
./start.sh

# Or manually
Terminal 1: cd backend && python main.py
Terminal 2: ollama serve
Terminal 3: cd frontend && npm run dev
```

### Production (Example: Docker)

```dockerfile
# Backend Dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

# Frontend Dockerfile
FROM node:18 as build
WORKDIR /app
COPY package*.json .
RUN npm install
COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
```

## Future Enhancements

1. **Multi-document chat**: Query across multiple PDFs
2. **Document management**: List, delete individual docs
3. **Chat history**: Save conversation history
4. **Export**: Export chat as PDF/text
5. **Highlighting**: Show relevant sections in PDF
6. **Real-time**: WebSocket for streaming responses
7. **Advanced RAG**: Re-ranking, query expansion
8. **Fine-tuning**: Custom embeddings for domain
9. **Analytics**: Usage statistics, popular queries
10. **Mobile app**: React Native version

