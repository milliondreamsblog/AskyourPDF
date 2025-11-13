import PyPDF2
from pdf2image import convert_from_path
import pytesseract
from PIL import Image
import os
import logging

logger = logging.getLogger(__name__)


class PDFProcessor:
    def __init__(self):
        """Initialize PDF processor"""
        pass
    
    def extract_text_from_pdf(self, pdf_path: str) -> str:
        """Extract text from PDF using PyPDF2"""
        text = ""
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page_num, page in enumerate(pdf_reader.pages):
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
                    logger.info(f"Extracted text from page {page_num + 1}")
        except Exception as e:
            logger.error(f"Error extracting text from PDF: {str(e)}")
        
        return text
    
    def extract_text_with_ocr(self, pdf_path: str) -> str:
        """Extract text using OCR for image-based PDFs"""
        text = ""
        try:
            # Convert PDF pages to images
            logger.info("Converting PDF to images for OCR...")
            images = convert_from_path(pdf_path, dpi=200)
            
            # Perform OCR on each image
            for i, image in enumerate(images):
                logger.info(f"Performing OCR on page {i + 1}/{len(images)}")
                page_text = pytesseract.image_to_string(image)
                text += page_text + "\n"
        except Exception as e:
            logger.error(f"Error performing OCR: {str(e)}")
            logger.warning("Make sure tesseract-ocr is installed on your system")
        
        return text
    
    def process_pdf(self, pdf_path: str) -> str:
        """
        Process PDF and extract text.
        First tries direct text extraction, then falls back to OCR if needed.
        """
        logger.info(f"Processing PDF: {pdf_path}")
        
        # Try direct text extraction first
        text = self.extract_text_from_pdf(pdf_path)
        
        # If little to no text was extracted, use OCR
        if len(text.strip()) < 100:
            logger.info("Direct text extraction yielded little content, trying OCR...")
            ocr_text = self.extract_text_with_ocr(pdf_path)
            if len(ocr_text.strip()) > len(text.strip()):
                text = ocr_text
        
        return text.strip()

