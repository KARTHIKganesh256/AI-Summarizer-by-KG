"""
AI Notes Summarizer - FastAPI Backend
Main API endpoints for text summarization
"""

from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional, Literal
import uvicorn
import os
from datetime import datetime

# Import summarization modules
from summarizer import SummarizerService

app = FastAPI(
    title="AI Notes Summarizer API",
    description="RESTful API for AI-powered text summarization using NLP & CNN",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize summarizer service
summarizer_service = SummarizerService()

# ============================================
# Request/Response Models
# ============================================

class SummarizeRequest(BaseModel):
    text: Optional[str] = None
    length: Literal["short", "medium", "long"] = "medium"
    language: str = "en"
    cnn_mode: bool = True

class SummarizeResponse(BaseModel):
    summary: str
    metrics: dict
    original_length: int
    summary_length: int
    processing_time: float

# ============================================
# Health Check
# ============================================

@app.get("/")
async def root():
    return {
        "message": "AI Notes Summarizer API",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/api/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }

# ============================================
# Summarization Endpoints
# ============================================

@app.post("/api/summarize", response_model=SummarizeResponse)
async def summarize(
    file: Optional[UploadFile] = File(None),
    text: Optional[str] = Form(None),
    length: str = Form("medium"),
    language: str = Form("en"),
    cnn_mode: bool = Form(True)
):
    """
    Main summarization endpoint
    
    Accepts either:
    - Text input via form data
    - File upload (PDF, DOCX, TXT)
    
    Returns:
    - Generated summary
    - Evaluation metrics (ROUGE, BERTScore)
    - Processing statistics
    """
    try:
        start_time = datetime.now()
        
        # Validate input
        if not text and not file:
            raise HTTPException(
                status_code=400,
                detail="Either 'text' or 'file' must be provided"
            )
        
        # Extract text from file if provided
        input_text = text
        if file:
            input_text = await extract_text_from_file(file)
            if not input_text or len(input_text.strip()) < 50:
                raise HTTPException(
                    status_code=400,
                    detail="File must contain at least 50 words"
                )
        
        if not input_text or len(input_text.strip()) < 50:
            raise HTTPException(
                status_code=400,
                detail="Text must contain at least 50 words"
            )
        
        # Generate summary
        result = await summarizer_service.summarize(
            text=input_text,
            length=length,
            language=language,
            cnn_mode=cnn_mode
        )
        
        processing_time = (datetime.now() - start_time).total_seconds()
        
        return SummarizeResponse(
            summary=result["summary"],
            metrics=result["metrics"],
            original_length=len(input_text),
            summary_length=len(result["summary"]),
            processing_time=round(processing_time, 2)
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing request: {str(e)}"
        )

@app.post("/api/summarize-text")
async def summarize_text(request: SummarizeRequest):
    """
    Alternative endpoint for JSON-based text summarization
    """
    try:
        if not request.text or len(request.text.strip()) < 50:
            raise HTTPException(
                status_code=400,
                detail="Text must contain at least 50 words"
            )
        
        start_time = datetime.now()
        
        result = await summarizer_service.summarize(
            text=request.text,
            length=request.length,
            language=request.language,
            cnn_mode=request.cnn_mode
        )
        
        processing_time = (datetime.now() - start_time).total_seconds()
        
        return SummarizeResponse(
            summary=result["summary"],
            metrics=result["metrics"],
            original_length=len(request.text),
            summary_length=len(result["summary"]),
            processing_time=round(processing_time, 2)
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing request: {str(e)}"
        )

# ============================================
# File Processing Utilities
# ============================================

async def extract_text_from_file(file: UploadFile) -> str:
    """
    Extract text from uploaded file (PDF, DOCX, TXT)
    """
    file_extension = os.path.splitext(file.filename)[1].lower()
    
    if file_extension == ".pdf":
        return await extract_text_from_pdf(file)
    elif file_extension == ".docx":
        return await extract_text_from_docx(file)
    elif file_extension == ".txt":
        content = await file.read()
        return content.decode("utf-8")
    else:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type: {file_extension}"
        )

async def extract_text_from_pdf(file: UploadFile) -> str:
    """Extract text from PDF file"""
    try:
        import PyPDF2
        import io
        
        content = await file.read()
        pdf_reader = PyPDF2.PdfReader(io.BytesIO(content))
        text = ""
        
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        
        return text
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Error reading PDF: {str(e)}"
        )

async def extract_text_from_docx(file: UploadFile) -> str:
    """Extract text from DOCX file"""
    try:
        from docx import Document
        import io
        
        content = await file.read()
        doc = Document(io.BytesIO(content))
        text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
        
        return text
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Error reading DOCX: {str(e)}"
        )

# ============================================
# Run Server
# ============================================

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )

