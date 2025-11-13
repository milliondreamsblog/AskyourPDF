# Quick Start Guide

## 🚀 Getting Started in 5 Minutes

### Step 1: Install Prerequisites

#### macOS
```bash
# Install Homebrew if not already installed
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install dependencies
brew install python node tesseract poppler

# Install Ollama (for local LLM)
brew install ollama
```

#### Ubuntu/Debian
```bash
# Update package list
sudo apt update

# Install dependencies
sudo apt install python3 python3-pip nodejs npm tesseract-ocr poppler-utils

# Install Ollama
curl https://ollama.ai/install.sh | sh
```

### Step 2: Quick Setup

```bash
# Clone or navigate to the project
cd chatApp

# Run setup script
./setup.sh

# Or manually:
# Backend
cd backend && pip install -r requirements.txt && cd ..

# Frontend  
cd frontend && npm install && cd ..
```

### Step 3: Pull an LLM (Optional but Recommended)

```bash
# Pull Llama 2 (4GB download)
ollama pull llama2

# OR pull Mistral (smaller, 4GB)
ollama pull mistral

# OR pull Phi (tiny, 1.6GB, faster but less capable)
ollama pull phi
```

### Step 4: Start the Application

#### Option A: Use the start script
```bash
./start.sh
```

#### Option B: Start manually (recommended for debugging)

**Terminal 1 - Backend:**
```bash
cd backend
python main.py
```

**Terminal 2 - Ollama (if using):**
```bash
ollama serve
```

**Terminal 3 - Frontend:**
```bash
cd frontend
npm run dev
```

### Step 5: Use the App

1. Open http://localhost:3000 in your browser
2. Click "Choose PDF file" and select a PDF
3. Click "Upload & Process"
4. Wait for processing (OCR may take 30s-2min for large PDFs)
5. Ask questions about your document!

## 💡 Example Questions

After uploading a PDF, try asking:
- "What is this document about?"
- "Summarize the main points"
- "What are the key findings?"
- "Explain [specific topic] from the document"

## 🔧 Troubleshooting

### Backend won't start
- Make sure port 8000 is not in use: `lsof -ti:8000`
- Check Python version: `python --version` (need 3.9+)
- Activate virtual environment if created: `source backend/venv/bin/activate`

### Frontend won't start
- Make sure port 3000 is not in use: `lsof -ti:3000`
- Clear node_modules and reinstall: `rm -rf node_modules && npm install`

### OCR not working
- Check Tesseract: `tesseract --version`
- macOS: `brew install tesseract`
- Ubuntu: `sudo apt-get install tesseract-ocr`

### PDF to image conversion fails
- Check Poppler: `pdftoppm -v`
- macOS: `brew install poppler`
- Ubuntu: `sudo apt-get install poppler-utils`

### No LLM / Ollama errors
- Check if Ollama is running: `curl http://localhost:11434/api/tags`
- Start Ollama: `ollama serve`
- Pull a model: `ollama pull llama2`
- The app will work with template responses if no LLM is available

### CORS errors in browser
- Make sure backend is running on port 8000
- Check that frontend is connecting to http://localhost:8000
- Check browser console for specific errors

## 📊 Performance Notes

- **First upload**: May take longer as models load into memory (30s-2min)
- **OCR processing**: 1-2 seconds per page with images
- **Query responses**: 2-10 seconds depending on LLM
  - Ollama + llama2: ~3-5 seconds
  - Ollama + phi: ~1-2 seconds (faster, less accurate)
  - HuggingFace API: ~5-10 seconds
  - Template fallback: <1 second

## 🎯 Best Practices

1. **PDF Size**: Keep PDFs under 50 pages for best performance
2. **Image Quality**: Higher DPI = better OCR but slower processing
3. **Questions**: Be specific and reference document content
4. **Model Choice**:
   - `llama2`: Best quality, slower (7B parameters)
   - `mistral`: Good balance (7B parameters)
   - `phi`: Fast, smaller vocabulary (2.7B parameters)

## 🔐 Using HuggingFace Instead of Ollama

If you don't want to run a local LLM:

1. Get a free API token: https://huggingface.co/settings/tokens
2. Create `backend/.env`:
   ```
   HF_API_TOKEN=your_token_here
   HF_MODEL=mistralai/Mistral-7B-Instruct-v0.1
   ```
3. Restart backend

Note: HuggingFace free tier may have rate limits and slower response times.

## 📚 Learn More

- FastAPI docs: https://fastapi.tiangolo.com/
- React docs: https://react.dev/
- ChromaDB docs: https://docs.trychroma.com/
- Ollama docs: https://ollama.ai/
- RAG tutorial: https://www.pinecone.io/learn/retrieval-augmented-generation/

## 🎉 You're Ready!

Start uploading PDFs and asking questions. The system will:
1. Extract all text (including from images)
2. Store it in a vector database
3. Retrieve relevant chunks for your questions
4. Generate intelligent answers using an LLM

Happy chatting! 🚀

