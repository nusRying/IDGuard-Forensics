import numpy as np
from PIL import Image
from app.core.forensics import calculate_lbp
from app.core.config import PRINT_MAX_HIST_MULTIPLIER

def detect_print(image: Image.Image) -> int:
    """
    Detects if the ID is printed on paper.
    Uses texture analysis (LBP) to identify halftone printing patterns.
    """
    # 1. Texture Analysis
    lbp = calculate_lbp(image)
    
    # Halftone patterns in printed documents often show high entropy in LBP maps
    hist, _ = np.histogram(lbp.ravel(), bins=np.arange(27), density=True)
    
    # Simplified heuristic: check for distribution of specific patterns
    # Higher uniformity (max(hist)) often indicates a primary source; 
    # Broad distributions (low max(hist)) indicate complex printed textures.
    print_confidence = int(min(100, (1.0 - np.max(hist)) * PRINT_MAX_HIST_MULTIPLIER))
    
    return print_confidence
