import chromadb
from sentence_transformers import SentenceTransformer
import os
import logging
from typing import List, Tuple
import requests

logger = logging.getLogger(__name__)


class RAGEngine:
    def __init__(self):
        """Initialize RAG engine with ChromaDB and embeddings"""
        # Initialize ChromaDB with new API
        self.client = chromadb.PersistentClient(path="./chroma_db")
        
        # Get or create collection
        try:
            self.collection = self.client.get_or_create_collection(
                name="pdf_documents",
                metadata={"hnsw:space": "cosine"}
            )
        except Exception as e:
            logger.error(f"Error creating collection: {e}")
            self.collection = self.client.get_collection(name="pdf_documents")
        
        # Initialize embedding model (free and runs locally)
        logger.info("Loading embedding model...")
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        logger.info("Embedding model loaded successfully")
        
        # Document counter
        self.doc_counter = 0
        
        # Check which LLM to use
        self.llm_type = self._detect_llm()
    
    def _detect_llm(self) -> str:
        """Detect which LLM is available"""
        # Try Ollama first (local)
        try:
            response = requests.get("http://localhost:11434/api/tags", timeout=2)
            if response.status_code == 200:
                logger.info("Using Ollama for LLM")
                return "ollama"
        except:
            pass
        
        # Check for HuggingFace token
        hf_token = os.getenv("HF_API_TOKEN")
        if hf_token and hf_token != "your_huggingface_token_here":
            logger.info("Using HuggingFace API for LLM")
            return "huggingface"
        
        # Fallback to simple template-based responses
        logger.warning("No LLM found, using template-based responses")
        return "template"
    
    def chunk_text(self, text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
        """Split text into overlapping chunks"""
        words = text.split()
        chunks = []
        
        for i in range(0, len(words), chunk_size - overlap):
            chunk = ' '.join(words[i:i + chunk_size])
            if chunk:
                chunks.append(chunk)
        
        return chunks
    
    def add_document(self, text: str, filename: str) -> str:
        """Add a document to the vector store"""
        # Split text into chunks
        chunks = self.chunk_text(text)
        logger.info(f"Split document into {len(chunks)} chunks")
        
        # Generate embeddings for each chunk
        embeddings = self.embedding_model.encode(chunks).tolist()
        
        # Prepare data for ChromaDB
        ids = [f"doc_{self.doc_counter}_chunk_{i}" for i in range(len(chunks))]
        metadatas = [{"filename": filename, "chunk_id": i} for i in range(len(chunks))]
        
        # Add to collection
        self.collection.add(
            embeddings=embeddings,
            documents=chunks,
            metadatas=metadatas,
            ids=ids
        )
        
        self.doc_counter += 1
        logger.info(f"Added {len(chunks)} chunks to vector store")
        
        return f"doc_{self.doc_counter - 1}"
    
    def retrieve_relevant_chunks(self, query: str, n_results: int = 3) -> Tuple[List[str], List[str]]:
        """Retrieve relevant chunks for a query"""
        # Generate query embedding
        query_embedding = self.embedding_model.encode([query]).tolist()
        
        # Query the collection
        results = self.collection.query(
            query_embeddings=query_embedding,
            n_results=n_results
        )
        
        documents = results['documents'][0] if results['documents'] else []
        metadatas = results['metadatas'][0] if results['metadatas'] else []
        sources = [m.get('filename', 'unknown') for m in metadatas]
        
        return documents, sources
    
    def generate_answer_ollama(self, query: str, context: str) -> str:
        """Generate answer using Ollama"""
        prompt = f"""Based on the following context, answer the question. If the answer cannot be found in the context, say "I don't have enough information to answer that question."

Context:
{context}

Question: {query}

Answer:"""
        
        try:
            response = requests.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": "phi3",  # or "mistral", "phi", etc.
                    "prompt": prompt,
                    "stream": False
                },
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json().get("response", "Sorry, I couldn't generate an answer.")
        except Exception as e:
            logger.error(f"Error calling Ollama: {e}")
        
        return "Error generating answer with Ollama. Please ensure Ollama is running."
    
    def generate_answer_huggingface(self, query: str, context: str) -> str:
        """Generate answer using HuggingFace API"""
        hf_token = os.getenv("HF_API_TOKEN")
        model = os.getenv("HF_MODEL", "mistralai/Mistral-7B-Instruct-v0.1")
        
        prompt = f"""Answer the question based on the context below. If you cannot answer based on the context, say so.

Context: {context}

Question: {query}

Answer:"""
        
        try:
            headers = {"Authorization": f"Bearer {hf_token}"}
            response = requests.post(
                f"https://api-inference.huggingface.co/models/{model}",
                headers=headers,
                json={"inputs": prompt, "parameters": {"max_new_tokens": 200}},
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                if isinstance(result, list) and len(result) > 0:
                    return result[0].get("generated_text", "").replace(prompt, "").strip()
        except Exception as e:
            logger.error(f"Error calling HuggingFace: {e}")
        
        return "Error generating answer with HuggingFace API."
    
    def generate_answer_template(self, query: str, context: str) -> str:
        """Generate a template-based answer (fallback)"""
        # Simple keyword-based response
        context_lower = context.lower()
        query_lower = query.lower()
        
        # Find sentences containing query keywords
        sentences = context.split('.')
        relevant_sentences = []
        
        query_words = set(query_lower.split())
        for sentence in sentences:
            sentence_words = set(sentence.lower().split())
            if query_words & sentence_words:  # If there's any overlap
                relevant_sentences.append(sentence.strip())
        
        if relevant_sentences:
            answer = '. '.join(relevant_sentences[:3]) + '.'
            return answer
        
        return f"Based on the document, here is the relevant information:\n\n{context[:500]}..."
    
    def query(self, question: str) -> Tuple[str, List[str]]:
        """Query the RAG system"""
        # Retrieve relevant chunks
        documents, sources = self.retrieve_relevant_chunks(question, n_results=3)
        
        if not documents:
            return "No relevant information found in the uploaded documents.", []
        
        # Combine retrieved chunks as context
        context = "\n\n".join(documents)
        
        # Generate answer based on available LLM
        if self.llm_type == "ollama":
            answer = self.generate_answer_ollama(question, context)
        elif self.llm_type == "huggingface":
            answer = self.generate_answer_huggingface(question, context)
        else:
            answer = self.generate_answer_template(question, context)
        
        return answer, list(set(sources))
    
    def clear(self):
        """Clear all documents from the collection"""
        try:
            self.client.delete_collection(name="pdf_documents")
            self.collection = self.client.create_collection(
                name="pdf_documents",
                metadata={"hnsw:space": "cosine"}
            )
            self.doc_counter = 0
            logger.info("Cleared all documents")
        except Exception as e:
            logger.error(f"Error clearing documents: {e}")

