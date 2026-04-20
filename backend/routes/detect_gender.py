"""
Gender detection endpoint.
POST /detect-gender — upload a face image, get gender back.
"""
import logging
from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel

from services.gender_detect import detect_gender
from utils.file_manager import save_image_file

logger = logging.getLogger(__name__)
router = APIRouter(tags=["Utilities"])


class GenderResponse(BaseModel):
    gender: str  # "Man" or "Woman"


@router.post("/detect-gender", response_model=GenderResponse)
async def detect_gender_endpoint(
    image: UploadFile = File(..., description="Face image"),
):
    try:
        image_path = await save_image_file(image, prefix="gender_check")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    try:
        gender = detect_gender(image_path)
    except Exception as e:
        logger.warning(f"Gender detection failed: {e}")
        gender = "Man"

    return GenderResponse(gender=gender)
