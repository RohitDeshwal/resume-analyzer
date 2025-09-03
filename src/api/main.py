import os
import shutil
import tempfile
from typing import List, Optional

from fastapi import FastAPI, File, Form, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from ..matching.resume_matcher import ResumeMatcher

app = FastAPI(title="Resume Analyzer API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

matcher = ResumeMatcher()


@app.post("/analyze")
async def analyze_resumes(
    job_description: str = Form(...), resume_files: List[UploadFile] = File(...)
):
    """Analyze uploaded resumes against job description"""

    with tempfile.TemporaryDirectory() as temp_dir:
        # Save uploaded files
        resume_paths = []
        for file in resume_files:
            file_path = os.path.join(temp_dir, file.filename)
            with open(file_path, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)
            resume_paths.append(file_path)

        # Save job description
        job_file_path = os.path.join(temp_dir, "job_description.txt")
        with open(job_file_path, "w", encoding="utf-8") as f:
            f.write(job_description)

        # Run analysis
        try:
            results = matcher.run_full_analysis(temp_dir, job_file_path)
            return {"success": True, "data": results}
        except Exception as e:
            return {"success": False, "error": str(e)}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
