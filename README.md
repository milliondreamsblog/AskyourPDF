# PDF Chat API

[![Watch the demo](https://img.youtube.com/vi/eWiyWnbZwyU/0.jpg)](https://www.youtube.com/watch?v=eWiyWnbZwyU)

## Overview  
This project provides a REST API built with **FastAPI** for uploading PDF documents, extracting text (including OCR), and then asking questions about the documents using a RAG (Retrieval-Augmented Generation) engine.

## Features  
- Upload PDF files via `POST /upload`  
- Extract text from PDFs (including OCR)  
- Store document content in a vector database for semantic search  
- Ask questions about uploaded documents via `POST /query`  
- Clear all stored documents via `DELETE /documents`  
- Health and root endpoints for status checks (`GET /` and `GET /health`)  

## Quickstart  
### 1. Clone the repository  
```bash
git clone https://github.com/your-username/your-repo.git
cd your-repo
2. Install dependencies
Assuming you have Python 3.9+ installed:

bash
Copy code
pip install -r requirements.txt
3. Configure environment
Set the upload directory (optional):

bash
Copy code
export UPLOAD_DIR="./uploads"
On Windows PowerShell:

powershell
Copy code
$env:UPLOAD_DIR = ".\uploads"
4. Run the API
bash
Copy code
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
You should see:

pgsql
Copy code
INFO:     Started server
INFO:     PDF Chat API is running
5. Use the API
Upload a PDF:
POST /upload with form field file (must be .pdf)

Ask a question:
POST /query with JSON body:

json
Copy code
{
  "question": "Your question here",
  "session_id": "optional-session-string"
}
Clear documents:
DELETE /documents

Code-Structure & Key Components
main.py – Contains the FastAPI app, endpoints and request/response models

pdf_processor.py – Module responsible for extracting text from PDFs

rag_engine.py – RAG engine module that adds documents to vector store and performs queries

UPLOAD_DIR – Directory where uploaded PDFs are stored (default ./uploads)

Logging is configured to INFO level

API Reference
Endpoint	Method	Description
/	GET	Returns { "message": "PDF Chat API is running" }
/health	GET	Returns { "status": "healthy" }
/upload	POST	Uploads and processes a PDF file
/query	POST	Queries the vector store with a question
/documents	DELETE	Clears all stored documents

/upload request example
bash
Copy code
curl -X POST "http://localhost:8000/upload" \
     -F "file=@/path/to/your/file.pdf"
/query request example
bash
Copy code
curl -X POST "http://localhost:8000/query" \
     -H "Content-Type: application/json" \
     -d '{"question":"What is the main topic of the document?"}'
Contributing
Contributions, issues and feature requests are welcome!
Please make sure to open an issue first to discuss what you would like to change.

License
MIT License

Acknowledgements
Thanks to all the open-source libraries and communities that make building this possible.

yaml
Copy code

---

Let me know if you’d like me to **tailor the README further** (e.g., add badges, CI/DevOps section, architecture diagram, deployment instructions) or **adjust wording** for your project.
::contentReference[oaicite:1]{index=1}
