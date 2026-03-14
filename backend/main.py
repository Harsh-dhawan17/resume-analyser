from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from parser_utils import extract_text_from_pdf, extract_text_from_docx
from ai_analyzer import analyze_resume
import os
import json

app = FastAPI()

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Backend is working"}

@app.post("/upload-resume/")
async def upload_resume(file: UploadFile = File(...)):
    content = ""
    if file.filename.endswith(".pdf"):
        content = extract_text_from_pdf(file.file)
    elif file.filename.endswith(".docx"):
        content = extract_text_from_docx(file.file)
    else:
        return {"error": "Unsupported file format"}

    return {"extracted_text": content[:1000]}

@app.post("/analyze-resume/")
async def analyze_resume_api(file: UploadFile = File(...)):
    content = ""
    if file.filename.endswith(".pdf"):
        content = extract_text_from_pdf(file.file)
    elif file.filename.endswith(".docx"):
        content = extract_text_from_docx(file.file)
    else:
        return {"error": "Unsupported file format"}

    feedback = analyze_resume(content)
    return {"feedback": feedback}

# Password management
USER_DATA_PATH = "user_data.json"

def load_user_data():
    if os.path.exists(USER_DATA_PATH):
        with open(USER_DATA_PATH, "r") as f:
            return json.load(f)
    return {"username": "admin@example.com", "password": "admin@example.com"}

def save_user_data(data):
    with open(USER_DATA_PATH, "w") as f:
        json.dump(data, f)

@app.post("/change-password/")
async def change_password(old_password: str = Form(...), new_password: str = Form(...)):
    user_data = load_user_data()
    if old_password != user_data["password"]:
        raise HTTPException(status_code=401, detail="Incorrect old password")

    user_data["password"] = new_password
    save_user_data(user_data)
    return {"message": "Password changed successfully"}
