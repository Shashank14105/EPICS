from pathlib import Path
import numpy as np
from ultralytics import YOLO
from app.core.config import settings

CLASS_NAMES = {
    0: "longitudinal_crack",
    1: "transverse_crack",
    2: "alligator_crack",
    3: "pothole",
}

class RoadDamageDetector:
    def __init__(self):
        self.model = None
        self.model_path = settings.model_path
        if Path(self.model_path).is_file():
            self.model = YOLO(self.model_path)

    @property
    def is_loaded(self):
        return self.model is not None

    def predict(self, image: np.ndarray) -> list[dict]:
        if self.model is None:
            raise RuntimeError("Model weights are unavailable.")
        result = self.model.predict(
            source=image, conf=settings.confidence_threshold,
            imgsz=settings.image_size, verbose=False
        )[0]
        detections = []
        if result.boxes is None:
            return detections
        for box in result.boxes:
            cid = int(box.cls.item())
            xyxy = box.xyxy[0].tolist()
            detections.append({
                "class_id": cid,
                "class_name": CLASS_NAMES.get(cid, f"class_{cid}"),
                "confidence": float(box.conf.item()),
                "bbox": dict(x1=float(xyxy[0]), y1=float(xyxy[1]),
                             x2=float(xyxy[2]), y2=float(xyxy[3]))
            })
        return detections

detector = RoadDamageDetector()
