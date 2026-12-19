from fastapi import APIRouter,UploadFile, File, HTTPException
import os
import uuid
from ..config import ALLOWED_EXTENSIONS,MAX_FILE_SIZE_MB,UPLOAD_DIR 
from ..service.document_parser import extract_text
from ..models import Contract


router = APIRouter(
    prefix="/contracts",
    tags=["contracts"]
)

@router.post("/upload")
async def upload_contract(
    file: UploadFile = File(...)
):
    """Upload a PDF or TXT contract for analysis."""
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="File type not allowed")

    content = await file.read()

    size_mb = len(content) / (1024 * 1024)
    if size_mb > MAX_FILE_SIZE_MB:
        raise HTTPException(status_code=400, detail=f"File size exceeds {MAX_FILE_SIZE_MB} MB limit")

    os.makedirs("UPLOAD_DIR", exist_ok=True)
    unique_filename = f"{uuid.uuid4()}{ext}"
    file_path = os.path.join(UPLOAD_DIR, unique_filename) 

    with open(file_path, "wb") as f:
        f.write(content)


    parsed_text = extract_text(file_path)

    contract_data = Contract(
        filename=unique_filename,
        original_name=file.filename,
        text_content=parsed_text if isinstance(parsed_text, str) else parsed_text.get("text", ""),
        page_count=parsed_text.get("page_count", 0) if isinstance(parsed_text, dict) else len(parsed_text.splitlines()) if isinstance(parsed_text, str) else 0,
        word_count=len(parsed_text.split()) if isinstance(parsed_text, str) else 0,
    )