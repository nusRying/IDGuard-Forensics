import numpy as np
import cv2
from PIL import Image
from app.core.forensics import calculate_fft
from app.core.config import SCREEN_HIGH_FREQ_PERCENTILE, SCREEN_ENERGY_MULTIPLIER

def detect_screen(image: Image.Image) -> int:
    """
    Detects if the image was taken from a digital screen.
    Uses FFT to detect Moiré patterns.
    """
    # 1. Frequency Domain Analysis
    magnitude_spectrum = calculate_fft(image)
    
    # 2. Peak Analysis
    # We look for regular peaks away from the center which indicate Moiré
    center_y, center_x = magnitude_spectrum.shape[0] // 2, magnitude_spectrum.shape[1] // 2
    
    # Filter out the DC component (center) to avoid bias from overall brightness
    magnitude_spectrum[center_y-20:center_y+20, center_x-20:center_x+20] = 0
    
    # Calculate energy in the high-frequency zones using a more selective percentile
    high_freq_threshold = np.percentile(magnitude_spectrum, SCREEN_HIGH_FREQ_PERCENTILE)
    high_freq_energy = np.mean(magnitude_spectrum > high_freq_threshold)
    
    # Normalize to 0-100 using calibrated multiplier
    confidence = int(min(100, high_freq_energy * SCREEN_ENERGY_MULTIPLIER))
    
    return confidence
