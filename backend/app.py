from fastapi import FastAPI, HTTPException, Depends, Request, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional
import os
from dotenv import load_dotenv
from services.payperq_analyzer import analyze_resume
from services.pdf_parser import extract_text_from_pdf, validate_pdf_file

# Load environment variables
load_dotenv()

app = FastAPI(title="AI Resume Analyzer API", version="1.0.0")

# CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory session storage (for demo purposes)
sessions = {}

class LoginRequest(BaseModel):
    username: str
    password: str

class ResumeAnalysisRequest(BaseModel):
    resume_text: str

class UserSession(BaseModel):
    username: str
    is_authenticated: bool = True

@app.get("/")
async def root():
    return {"message": "AI Resume Analyzer API is running"}

@app.post("/login")
async def login(request: LoginRequest):
    """Mock login endpoint - accepts any username/password for demo"""
    if not request.username or not request.password:
        raise HTTPException(status_code=400, detail="Username and password required")
    
    # Generate a simple session token
    session_token = f"session_{request.username}_{len(sessions)}"
    sessions[session_token] = UserSession(username=request.username)
    
    return {
        "message": "Login successful",
        "session_token": session_token,
        "username": request.username
    }

@app.get("/verify-session")
async def verify_session(session_token: str):
    """Verify if session token is valid"""
    if session_token not in sessions:
        raise HTTPException(status_code=401, detail="Invalid session")
    
    return {
        "valid": True,
        "username": sessions[session_token].username
    }

@app.post("/analyze_resume")
async def analyze_resume_endpoint(request: ResumeAnalysisRequest):
    """Analyze resume using PayperQ API"""
    if not request.resume_text.strip():
        raise HTTPException(status_code=400, detail="Resume text is required")
    
    try:
        # Call PayperQ API
        result = analyze_resume(request.resume_text)
        return {
            "success": True,
            "analysis": result,
            "message": "Resume analyzed successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

@app.post("/upload_pdf")
async def upload_pdf(file: UploadFile = File(...)):
    """Upload and analyze PDF resume"""
    # Validate file
    file_content = await file.read()
    is_valid, error_message = validate_pdf_file(file_content, file.filename)
    
    if not is_valid:
        raise HTTPException(status_code=400, detail=error_message)
    
    # Extract text from PDF
    resume_text = extract_text_from_pdf(file_content)
    
    if not resume_text:
        raise HTTPException(status_code=400, detail="Could not extract text from PDF")
    
    try:
        # Analyze the extracted text
        result = analyze_resume(resume_text)
        return {
            "success": True,
            "analysis": result,
            "extracted_text": resume_text,
            "filename": file.filename,
            "message": "PDF analyzed successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

@app.post("/logout")
async def logout(session_token: str):
    """Logout and invalidate session"""
    if session_token in sessions:
        del sessions[session_token]
    
    return {"message": "Logged out successfully"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
