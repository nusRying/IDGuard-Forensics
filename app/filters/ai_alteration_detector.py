import numpy as np
from PIL import Image
from app.core.forensics import calculate_fft, calculate_prnu_consistency
from app.core.config import AI_FFT_MULTIPLIER, AI_PRNU_MULTIPLIER

def detect_ai_alteration(image: Image.Image) -> int:
    """
    Detects if the image is AI-generated or has AI-based alterations.
    Uses an ensemble of Frequency Domain Analysis and PRNU consistency.
    """
    # 1. Frequency Domain Analysis (Upsampling artifacts)
    magnitude_spectrum = calculate_fft(image)
    h, w = magnitude_spectrum.shape
    roi = magnitude_spectrum[int(h*0.1):int(h*0.9), int(w*0.1):int(w*0.9)]
    fft_score = np.sum(roi > (np.mean(magnitude_spectrum) + 3 * np.std(magnitude_spectrum)))
    
    # 2. PRNU Consistency Analysis (Sensor noise patterns)
    prnu_val = calculate_prnu_consistency(image)
    
    # 3. Weighted Consensus
    # Normalizing FFT score using calibrated multiplier
    norm_fft = min(100, (fft_score / (h * w)) * AI_FFT_MULTIPLIER)
    
    # Normalizing PRNU using calibrated multiplier
    norm_prnu = min(100, int(prnu_val * AI_PRNU_MULTIPLIER))
    
    # Combine results
    confidence = int(0.4 * norm_fft + 0.6 * norm_prnu)
    
    return confidence
