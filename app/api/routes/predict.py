from fastapi import APIRouter, File, HTTPException, UploadFile
from app.core.config import settings
from app.schemas.prediction import PredictionResponse
from app.services.detector import detector
from app.services.severity import calculate_visual_condition_score
from app.utils.image import decode_image

router = APIRouter()

@router.post("/predict", response_model=PredictionResponse)
async def predict(file: UploadFile = File(...)):
    if file.content_type not in {"image/jpeg", "image/png", "image/webp"}:
        raise HTTPException(415, "Upload a JPG, PNG, or WEBP image.")
    content = await file.read()
    if not content:
        raise HTTPException(400, "Uploaded file is empty.")
    if len(content) > settings.max_upload_mb * 1024 * 1024:
        raise HTTPException(413, f"Image exceeds {settings.max_upload_mb} MB.")
    try:
        image = decode_image(content)
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc
    if not detector.is_loaded:
        raise HTTPException(503, "Model unavailable. Place trained best.pt in weights/.")
    detections = detector.predict(image)
    score = calculate_visual_condition_score(detections, image.shape[0], image.shape[1])
    return PredictionResponse(
        filename=file.filename or "uploaded-image",
        image_width=int(image.shape[1]), image_height=int(image.shape[0]),
        detection_count=len(detections), detections=detections,
        visual_condition_score=score,
        score_note="Experimental visual score; not an engineering-certified pavement index."
    )
