import PyPDF2
import io
from typing import Optional

def extract_text_from_pdf(pdf_file_content: bytes) -> Optional[str]:
    """
    Extract text content from PDF file bytes
    
    Args:
        pdf_file_content (bytes): PDF file content as bytes
        
    Returns:
        Optional[str]: Extracted text content or None if extraction fails
    """
    try:
        # Create a BytesIO object from the PDF content
        pdf_io = io.BytesIO(pdf_file_content)
        
        # Create PDF reader object
        pdf_reader = PyPDF2.PdfReader(pdf_io)
        
        # Extract text from all pages
        text_content = ""
        for page_num in range(len(pdf_reader.pages)):
            page = pdf_reader.pages[page_num]
            text_content += page.extract_text() + "\n"
        
        # Clean up the text
        text_content = text_content.strip()
        
        if not text_content:
            return None
            
        return text_content
        
    except Exception as e:
        print(f"Error extracting text from PDF: {str(e)}")
        return None

def validate_pdf_file(file_content: bytes, filename: str) -> tuple[bool, str]:
    """
    Validate PDF file
    
    Args:
        file_content (bytes): PDF file content
        filename (str): Original filename
        
    Returns:
        tuple[bool, str]: (is_valid, error_message)
    """
    # Check file extension
    if not filename.lower().endswith('.pdf'):
        return False, "File must be a PDF"
    
    # Check file size (max 10MB)
    max_size = 10 * 1024 * 1024  # 10MB
    if len(file_content) > max_size:
        return False, "File size must be less than 10MB"
    
    # Check if file is empty
    if len(file_content) == 0:
        return False, "File is empty"
    
    # Try to read the PDF to validate it's a proper PDF
    try:
        pdf_io = io.BytesIO(file_content)
        pdf_reader = PyPDF2.PdfReader(pdf_io)
        
        # Check if PDF has pages
        if len(pdf_reader.pages) == 0:
            return False, "PDF file has no pages"
            
        return True, ""
        
    except Exception as e:
        return False, f"Invalid PDF file: {str(e)}"
