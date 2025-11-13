# PDF Chat App with OCR and RAG

A modern chat application that allows users to upload PDF files (including those with images), extract text using OCR, and ask questions about the content using an open-source LLM with RAG (Retrieval Augmented Generation).

## Features

- 📄 **PDF Upload** - Support for PDF files with both text and images
- 🔍 **OCR Processing** - Extracts text from images using Tesseract OCR
- 💬 **Intelligent Q&A** - Ask questions about uploaded documents
- 🧠 **RAG Implementation** - Uses vector embeddings and semantic search
- 🤖 **Open Source LLM** - Supports Ollama (local) or HuggingFace API (free)
- ⚡ **Modern UI** - Beautiful React frontend with real-time chat interface

## Tech Stack

### Backend
- **Python 3.9+**
- **FastAPI** - Modern web framework
- **PyPDF2** - PDF text extraction
- **pdf2image + Tesseract** - OCR for images
- **ChromaDB** - Vector database for document storage
- **Sentence Transformers** - Text embeddings (all-MiniLM-L6-v2)
- **Ollama / HuggingFace** - LLM inference

### Frontend
- **React 18**
- **Vite** - Fast build tool
- **Axios** - HTTP client
- **Modern CSS** - Beautiful gradient UI

## Architecture

```
User Upload PDF
    ↓
PDF Processing (PyPDF2 + OCR)
    ↓
Text Chunking
    ↓
Generate Embeddings (SentenceTransformer)
    ↓
Store in Vector DB (ChromaDB)
    ↓
User Query → Semantic Search → Retrieve Relevant Chunks
    ↓
Generate Answer (LLM with context)
    ↓
Return Response
```

## Installation

### Prerequisites

1. **Python 3.9+**
2. **Node.js 16+**
3. **Tesseract OCR**
   ```bash
   # macOS
   brew install tesseract
   
   # Ubuntu/Debian
   sudo apt-get install tesseract-ocr
   
   # Windows - Download from:
   # https://github.com/UB-Mannheim/tesseract/wiki
   ```

4. **Poppler** (for PDF to image conversion)
   ```bash
   # macOS
   brew install poppler
   
   # Ubuntu/Debian
   sudo apt-get install poppler-utils
   
   # Windows - Download from:
   # http://blog.alivate.com.au/poppler-windows/
   ```

5. **Ollama** (recommended for local LLM)
   ```bash
   # Download and install from: https://ollama.ai
   
   # Pull a model
   ollama pull llama2
   # or
   ollama pull mistral
   ```

### Backend Setup

```bash
cd backend

# Install Python dependencies
pip install -r requirements.txt

# Copy environment file (optional, works without it)
cp .env.example .env

# Run the server
python main.py
```

The API will be available at `http://localhost:8000`

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Run the development server
npm run dev
```

The app will be available at `http://localhost:3000`

## Usage

1. **Start the Backend**
   ```bash
   cd backend
   python main.py
   ```

2. **Start Ollama** (if using local LLM)
   ```bash
   ollama serve
   ```

3. **Start the Frontend**
   ```bash
   cd frontend
   npm run dev
   ```

4. **Use the App**
   - Open `http://localhost:3000` in your browser
   - Upload a PDF file
   - Wait for processing (OCR may take a moment for image-heavy PDFs)
   - Ask questions about the document content!

## LLM Options

### Option 1: Ollama (Recommended - Free & Local)

- **Pros**: Free, private, fast, no API limits
- **Setup**: Install Ollama and pull a model
  ```bash
  ollama pull llama2
  ollama serve
  ```

### Option 2: HuggingFace API (Free Tier)

- **Pros**: No local resources needed, access to many models
- **Setup**: Get a free API token from https://huggingface.co/settings/tokens
- **Config**: Add to `backend/.env`:
  ```
  HF_API_TOKEN=your_token_here
  HF_MODEL=mistralai/Mistral-7B-Instruct-v0.1
  ```

### Option 3: Template-based (Fallback)

- If no LLM is available, the system will use simple keyword matching
- Not as intelligent but still functional for basic queries

## API Endpoints

- `GET /` - API info
- `GET /health` - Health check
- `POST /upload` - Upload PDF file
- `POST /query` - Ask a question
- `DELETE /documents` - Clear all documents

## Project Structure

```
chatApp/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── pdf_processor.py     # PDF & OCR processing
│   ├── rag_engine.py        # RAG implementation
│   ├── requirements.txt     # Python dependencies
│   └── README.md           # Backend documentation
├── frontend/
│   ├── src/
│   │   ├── App.jsx         # Main React component
│   │   ├── App.css         # Styling
│   │   ├── main.jsx        # Entry point
│   │   └── index.css       # Global styles
│   ├── index.html          # HTML template
│   ├── package.json        # Node dependencies
│   └── vite.config.js      # Vite configuration
└── README.md               # This file
```

## How RAG Works

1. **Document Upload**: PDF is uploaded and text is extracted (including OCR for images)
2. **Chunking**: Text is split into overlapping chunks (~500 words)
3. **Embedding**: Each chunk is converted to a vector embedding
4. **Storage**: Embeddings are stored in ChromaDB vector database
5. **Query**: User asks a question
6. **Retrieval**: Most relevant chunks are retrieved using semantic similarity
7. **Generation**: LLM generates an answer based on the retrieved context

## Troubleshooting

### Tesseract not found
- Make sure Tesseract is installed and in your PATH
- macOS: `brew install tesseract`
- Test: `tesseract --version`

### Poppler not found
- Make sure Poppler is installed
- macOS: `brew install poppler`
- Test: `pdftoppm -v`

### Ollama connection error
- Make sure Ollama is running: `ollama serve`
- Check if a model is installed: `ollama list`
- Pull a model if needed: `ollama pull llama2`

### CORS errors
- Make sure both backend (port 8000) and frontend (port 3000) are running
- Check that the API_BASE_URL in `frontend/src/App.jsx` is correct

## Performance Tips

- For large PDFs, OCR processing may take time (1-2 minutes for 50+ pages)
- The first query may be slower as models load into memory
- Use smaller, focused PDFs for best results
- Ollama with llama2/mistral provides the best balance of speed and quality

## License

MIT License - Feel free to use this for learning and projects!

## Credits

Built with:
- FastAPI, React, ChromaDB, Sentence Transformers, Tesseract OCR
- Supports Ollama and HuggingFace LLMs

