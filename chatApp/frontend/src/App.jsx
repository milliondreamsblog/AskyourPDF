import React, { useState, useRef, useEffect } from 'react';
import axios from 'axios';
import './App.css';

const API_BASE_URL = 'http://localhost:8000';

function App() {
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [uploadedFile, setUploadedFile] = useState(null);
  const [messages, setMessages] = useState([]);
  const [inputMessage, setInputMessage] = useState('');
  const [isTyping, setIsTyping] = useState(false);
  const chatEndRef = useRef(null);
  const fileInputRef = useRef(null);

  const scrollToBottom = () => {
    chatEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    if (selectedFile && selectedFile.type === 'application/pdf') {
      setFile(selectedFile);
    } else {
      alert('Please select a valid PDF file');
    }
  };

  const handleUpload = async () => {
    if (!file) {
      alert('Please select a PDF file first');
      return;
    }

    setUploading(true);
    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await axios.post(`${API_BASE_URL}/upload`, formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });

      setUploadedFile(response.data.filename);
      setMessages([
        {
          type: 'system',
          text: `✓ Successfully uploaded and processed "${response.data.filename}". ${response.data.text_length} characters extracted. You can now ask questions about the document!`,
        },
      ]);
      setFile(null);
      if (fileInputRef.current) {
        fileInputRef.current.value = '';
      }
    } catch (error) {
      console.error('Upload error:', error);
      alert(error.response?.data?.detail || 'Error uploading file');
    } finally {
      setUploading(false);
    }
  };

  const handleSendMessage = async (e) => {
    e.preventDefault();
    
    if (!inputMessage.trim()) return;
    
    if (!uploadedFile) {
      alert('Please upload a PDF file first');
      return;
    }

    const userMessage = inputMessage.trim();
    setInputMessage('');
    
    // Add user message
    setMessages((prev) => [...prev, { type: 'user', text: userMessage }]);
    setIsTyping(true);

    try {
      const response = await axios.post(`${API_BASE_URL}/query`, {
        question: userMessage,
      });

      // Add bot response
      setMessages((prev) => [
        ...prev,
        {
          type: 'bot',
          text: response.data.answer,
          sources: response.data.sources,
        },
      ]);
    } catch (error) {
      console.error('Query error:', error);
      setMessages((prev) => [
        ...prev,
        {
          type: 'error',
          text: error.response?.data?.detail || 'Error processing your question',
        },
      ]);
    } finally {
      setIsTyping(false);
    }
  };

  const handleClearDocuments = async () => {
    if (!window.confirm('Are you sure you want to clear all documents?')) {
      return;
    }

    try {
      await axios.delete(`${API_BASE_URL}/documents`);
      setUploadedFile(null);
      setMessages([]);
      setFile(null);
      if (fileInputRef.current) {
        fileInputRef.current.value = '';
      }
      alert('All documents cleared successfully');
    } catch (error) {
      console.error('Clear error:', error);
      alert('Error clearing documents');
    }
  };

  return (
    <div className="app-container">
      <div className="chat-container">
        <div className="header">
          <h1>📄 PDF Chat Assistant</h1>
          <p>Upload a PDF and ask questions about its content</p>
        </div>

        <div className="upload-section">
          <div className="upload-controls">
            <input
              ref={fileInputRef}
              type="file"
              accept=".pdf"
              onChange={handleFileChange}
              className="file-input"
              id="file-upload"
            />
            <label htmlFor="file-upload" className="file-label">
              {file ? file.name : 'Choose PDF file'}
            </label>
            <button
              onClick={handleUpload}
              disabled={!file || uploading}
              className="upload-button"
            >
              {uploading ? 'Processing...' : 'Upload & Process'}
            </button>
          </div>
          
          {uploadedFile && (
            <div className="uploaded-info">
              <span className="uploaded-file">Current: {uploadedFile}</span>
              <button onClick={handleClearDocuments} className="clear-button">
                Clear All
              </button>
            </div>
          )}
        </div>

        <div className="chat-messages">
          {messages.length === 0 && (
            <div className="empty-state">
              <p>👋 Upload a PDF file to get started!</p>
              <p className="empty-state-sub">
                The system will extract text (including from images using OCR) and you can ask questions about the content.
              </p>
            </div>
          )}
          
          {messages.map((message, index) => (
            <div key={index} className={`message ${message.type}`}>
              {message.type === 'user' && <div className="message-avatar">You</div>}
              {message.type === 'bot' && <div className="message-avatar">🤖</div>}
              {message.type === 'system' && <div className="message-avatar">ℹ️</div>}
              
              <div className="message-content">
                <p>{message.text}</p>
                {message.sources && message.sources.length > 0 && (
                  <div className="sources">
                    <small>Sources: {message.sources.join(', ')}</small>
                  </div>
                )}
              </div>
            </div>
          ))}
          
          {isTyping && (
            <div className="message bot">
              <div className="message-avatar">🤖</div>
              <div className="message-content typing">
                <span></span>
                <span></span>
                <span></span>
              </div>
            </div>
          )}
          
          <div ref={chatEndRef} />
        </div>

        <form onSubmit={handleSendMessage} className="input-section">
          <input
            type="text"
            value={inputMessage}
            onChange={(e) => setInputMessage(e.target.value)}
            placeholder={uploadedFile ? "Ask a question about the document..." : "Upload a PDF first..."}
            disabled={!uploadedFile || isTyping}
            className="message-input"
          />
          <button
            type="submit"
            disabled={!uploadedFile || !inputMessage.trim() || isTyping}
            className="send-button"
          >
            Send
          </button>
        </form>
      </div>
    </div>
  );
}

export default App;

