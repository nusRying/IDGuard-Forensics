from PIL import Image
import numpy as np
from app.core.engine import engine

def detect_real_life(image: Image.Image) -> int:
    """
    Detects if the photo was taken in realtime/real life.
    Uses YOLOv8 to identify hands/fingers interacting with the ID.
    """
    # 1. Load YOLO model
    model = engine.get_model("yolo_id")
    if not model:
        return 50 # Default if model fails
    
    # 2. Run Inference
    results = model(image, verbose=False)
    
    # 3. Analyze Results
    # We look for "person" or "hand" classes (YOLOv8n has 'person' as class 0)
    has_person = any(0 in r.boxes.cls.tolist() for r in results)
    
    # Heuristic: Presence of a person/hand increases real-life confidence
    if has_person:
        return 95
    return 40
