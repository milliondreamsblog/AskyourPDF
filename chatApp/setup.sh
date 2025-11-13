#!/bin/bash

# Setup script for PDF Chat App

echo "🚀 Setting up PDF Chat App..."

# Check for Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.9 or higher."
    exit 1
fi

# Check for Node.js
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js 16 or higher."
    exit 1
fi

# Check for Tesseract
if ! command -v tesseract &> /dev/null; then
    echo "⚠️  Tesseract is not installed."
    echo "   macOS: brew install tesseract"
    echo "   Ubuntu: sudo apt-get install tesseract-ocr"
    read -p "Continue anyway? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# Check for Poppler
if ! command -v pdftoppm &> /dev/null; then
    echo "⚠️  Poppler is not installed."
    echo "   macOS: brew install poppler"
    echo "   Ubuntu: sudo apt-get install poppler-utils"
    read -p "Continue anyway? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# Setup Backend
echo ""
echo "📦 Setting up backend..."
cd backend

# Create virtual environment (optional but recommended)
read -p "Create Python virtual environment? (recommended) (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    python3 -m venv venv
    source venv/bin/activate
    echo "✓ Virtual environment created and activated"
fi

# Install Python dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt

# Create uploads directory
mkdir -p uploads
echo "✓ Backend setup complete"

# Setup Frontend
echo ""
echo "📦 Setting up frontend..."
cd ../frontend
npm install
echo "✓ Frontend setup complete"

cd ..

# Check for Ollama
echo ""
if ! command -v ollama &> /dev/null; then
    echo "ℹ️  Ollama is not installed (optional but recommended)"
    echo "   Download from: https://ollama.ai"
    echo "   After installing, run: ollama pull llama2"
else
    echo "✓ Ollama is installed"
    if ollama list | grep -q "llama2\|mistral"; then
        echo "✓ LLM model found"
    else
        echo "⚠️  No LLM model found. Run: ollama pull llama2"
    fi
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "To start the application:"
echo "1. Terminal 1 - Backend:"
echo "   cd backend"
echo "   python main.py"
echo ""
echo "2. Terminal 2 - Ollama (if using):"
echo "   ollama serve"
echo ""
echo "3. Terminal 3 - Frontend:"
echo "   cd frontend"
echo "   npm run dev"
echo ""
echo "4. Open http://localhost:3000 in your browser"

