import numpy as np
from PIL import Image
from app.core.forensics import calculate_ela, calculate_illumination_consistency
from app.core.ocr import check_structural_integrity
from app.core.config import TAMPER_ELA_MULTIPLIER, TAMPER_ILLUM_MULTIPLIER, TAMPER_STRUCT_MULTIPLIER

def detect_tampering(image: Image.Image) -> int:
    """
    Detects superimposed elements (stickers, pasted photos).
    Uses ELA, Illumination Consistency, and OCR Structural Alignment.
    """
    # 1. Error Level Analysis (Compression)
    ela_diff = calculate_ela(image)
    ela_score = (np.std(ela_diff) / (np.mean(ela_diff) + 1)) * TAMPER_ELA_MULTIPLIER
    
    # 2. Illumination Consistency (Lighting)
    illum_var = calculate_illumination_consistency(image)
    illum_score = min(100, illum_var * TAMPER_ILLUM_MULTIPLIER)
    
    # 3. Structural Integrity (OCR Alignment)
    struct_anomaly = check_structural_integrity(image)
    struct_score = min(100, struct_anomaly * TAMPER_STRUCT_MULTIPLIER)
    
    # 4. Weighted Result
    tamper_confidence = int(min(100, (0.4 * ela_score + 0.2 * illum_score + 0.4 * struct_score)))
    
    return tamper_confidence
