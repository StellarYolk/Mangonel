import os
import tempfile
from pathlib import Path

from fastapi import APIRouter, File, HTTPException, Query, UploadFile
from fastapi.concurrency import run_in_threadpool
from groq import RateLimitError
from pydantic import ValidationError

from parsing.main import parse_resume
from parsing.schema import Resume

router = APIRouter()


@router.post("/parse", response_model=Resume)
async def parse_resume_endpoint(
    file: UploadFile = File(...),
    ocr: bool = Query(default=False, description="Enable OCR for scanned PDFs"),
):
    filename = file.filename or ""
    if not filename.lower().endswith(".pdf") and file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")

    data = await file.read()
    if not data:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")

    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(data)
            tmp_path = Path(tmp.name)

        return await run_in_threadpool(parse_resume, tmp_path, ocr)
    except ValidationError as e:
        raise HTTPException(status_code=422, detail=f"Failed to structure resume: {e}")
    except RateLimitError as e:
        raise HTTPException(status_code=429, detail="LLM rate limit reached. Please retry shortly.")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if tmp_path and tmp_path.exists():
            os.unlink(tmp_path)
