# PDF Chat Backend

## Prerequisites

1. **Python 3.9+**
2. **Tesseract OCR** (for image text extraction)
   - macOS: `brew install tesseract`
   - Ubuntu: `sudo apt-get install tesseract-ocr`
   - Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki

3. **Poppler** (for PDF to image conversion)
   - macOS: `brew install poppler`
   - Ubuntu: `sudo apt-get install poppler-utils`
   - Windows: Download from http://blog.alivate.com.au/poppler-windows/

## Setup

1. Install dependencies:
```bash
cd backend
pip install -r requirements.txt
```

2. Create environment file:
```bash
cp .env.example .env
```

3. **Option 1: Use Ollama (Recommended for local, free LLM)**
   - Install Ollama: https://ollama.ai
   - Pull a model: `ollama pull llama2` or `ollama pull mistral`
   - Start Ollama: `ollama serve`

4. **Option 2: Use HuggingFace API**
   - Get a free API token from https://huggingface.co/settings/tokens
   - Add it to `.env`: `HF_API_TOKEN=your_token_here`

## Running

```bash
python main.py
```

The API will be available at `http://localhost:8000`

## API Endpoints

- `POST /upload` - Upload a PDF file
- `POST /query` - Ask a question about uploaded documents
- `DELETE /documents` - Clear all documents
- `GET /health` - Health check

