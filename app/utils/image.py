from io import BytesIO
import numpy as np
from PIL import Image, UnidentifiedImageError

def decode_image(content: bytes) -> np.ndarray:
    try:
        return np.asarray(Image.open(BytesIO(content)).convert("RGB"))
    except (UnidentifiedImageError, OSError) as exc:
        raise ValueError("Uploaded file is not a valid image.") from exc
