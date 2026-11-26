from pydantic import BaseModel, Field

class BoundingBox(BaseModel):
    x1: float
    y1: float
    x2: float
    y2: float

class Detection(BaseModel):
    class_id: int
    class_name: str
    confidence: float = Field(ge=0, le=1)
    bbox: BoundingBox

class PredictionResponse(BaseModel):
    filename: str
    image_width: int
    image_height: int
    detection_count: int
    detections: list[Detection]
    visual_condition_score: float
    score_note: str
