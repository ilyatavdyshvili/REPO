from fastapi import FastAPI, UploadFile, File
import shutil
import os

from src.models.detector import analyze_image

app = FastAPI(title="Hidden Prompt Detector")

UPLOAD_DIR = "/tmp"

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = analyze_image(file_path)

    return result
