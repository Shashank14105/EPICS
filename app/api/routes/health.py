from fastapi import APIRouter
from app.services.detector import detector

router = APIRouter()

@router.get("/health")
def health():
    return {"status": "ok", "model_loaded": detector.is_loaded,
            "model_path": detector.model_path}
