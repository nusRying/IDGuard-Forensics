import numpy as np
from PIL import Image
from app.core.engine import engine

def check_structural_integrity(image: Image.Image):
    """
    Analyzes the structural alignment of text on the ID.
    Fraudulent edits often result in slightly misaligned text or inconsistent fonts.
    """
    reader = engine.get_model("ocr_reader")
    if not reader:
        return 0
    
    # 1. Run OCR
    # Convert PIL to numpy for EasyOCR
    img_np = np.array(image)
    results = reader.readtext(img_np)
    
    if not results:
        return 0

    # 2. Analyze Alignment
    # Results are in format: ([[x1,y1], [x2,y2], [x3,y3], [x4,y4]], text, confidence)
    y_variances = []
    confidences = []
    
    for box, text, conf in results:
        # Check if box is horizontal
        y_coords = [p[1] for p in box]
        y_variance = np.var(y_coords) # Low variance means perfectly horizontal
        y_variances.append(y_variance)
        confidences.append(conf)
        
    # 3. Heuristic: Misaligned text (skewed individual boxes)
    mean_y_var = np.mean(y_variances)
    
    # 4. Heuristic: Inconsistent OCR confidence (potential "patched" characters)
    mean_conf = np.mean(confidences)
    
    # Return a "Structural Anomaly Score"
    # Higher score = more likely to be tampered
    # High y-variance in individual lines suggests manual "cut and paste" jobs
    structural_score = (mean_y_var * 0.5) + ((1 - mean_conf) * 50)
    
    return structural_score
