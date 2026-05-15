import cv2
import numpy as np
from PIL import Image
import io
from skimage.feature import local_binary_pattern

def get_cv_image(image: Image.Image):
    """Converts PIL image to OpenCV BGR format."""
    return cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)

def calculate_fft(image: Image.Image):
    """
    Computes the 2D Fast Fourier Transform magnitude spectrum.
    Used to detect periodic patterns like Moiré from screens.
    """
    gray = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2GRAY)
    dft = np.fft.fft2(gray)
    dft_shift = np.fft.fftshift(dft)
    magnitude_spectrum = 20 * np.log(np.abs(dft_shift) + 1)
    return magnitude_spectrum

def calculate_ela(image: Image.Image, quality: int = 90):
    """
    Error Level Analysis (ELA) to detect inconsistent JPEG compression.
    Returns the difference image between original and resaved at 'quality'.
    """
    # 1. Save original to a buffer with specific quality
    buf = io.BytesIO()
    image.save(buf, format='JPEG', quality=quality)
    buf.seek(0)
    
    # 2. Reopen and compare
    resaved = Image.open(buf)
    
    # Convert both to arrays
    orig_arr = np.array(image).astype(np.float32)
    res_arr = np.array(resaved).astype(np.float32)
    
    # 3. Calculate absolute difference and amplify
    diff = np.abs(orig_arr - res_arr) * 20
    diff = np.clip(diff, 0, 255).astype(np.uint8)
    
    return diff

def calculate_lbp(image: Image.Image, radius: int = 3, n_points: int = 24):
    """
    Local Binary Patterns (LBP) for texture analysis.
    Useful for detecting halftone print patterns.
    """
    gray = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2GRAY)
    lbp = local_binary_pattern(gray, n_points, radius, method="uniform")
    return lbp

def calculate_blur(image: Image.Image):
    """Returns the Laplacian variance as a measure of focus/blur."""
    gray = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2GRAY)
    return cv2.Laplacian(gray, cv2.CV_64F).var()

def detect_edges(image: Image.Image):
    """Canny edge detection for structural analysis."""
    gray = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2GRAY)
    return cv2.Canny(gray, 100, 200)

def calculate_prnu_consistency(image: Image.Image):
    """
    Simplified PRNU (Photo Response Non-Uniformity) consistency check.
    Extracts high-frequency noise and checks for local variance anomalies.
    AI alterations or splicing often disrupt the uniform sensor noise pattern.
    """
    gray = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2GRAY).astype(np.float32)
    
    # 1. Extract Noise Component (using a denoising filter)
    # The noise is basically: Original - Denoised
    denoised = cv2.fastNlMeansDenoising(gray.astype(np.uint8), None, 10, 7, 21).astype(np.float32)
    noise = gray - denoised
    
    # 2. Calculate local noise variance in a sliding window
    kernel = np.ones((8, 8), np.float32) / 64
    mean_noise = cv2.filter2D(noise, -1, kernel)
    sq_noise = cv2.filter2D(noise**2, -1, kernel)
    noise_var = sq_noise - mean_noise**2
    
    # 3. Return the standard deviation of the noise variance map
    return np.std(noise_var)

def calculate_illumination_consistency(image: Image.Image):
    """
    Analyzes the consistency of light source direction across the image.
    Digitally superimposed elements often have inconsistent shadow/highlight vectors.
    """
    gray = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2GRAY)
    
    # 1. Calculate Intensity Gradients (Sobel)
    # These represent the direction of shading
    sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=5)
    sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=5)
    
    # 2. Calculate Gradient Direction
    direction = np.arctan2(sobely, sobelx)
    
    # 3. Analyze local consistency in blocks
    # We check if the dominant light direction in one region matches others
    h, w = gray.shape
    block_size = 32
    directions = []
    
    for i in range(0, h - block_size, block_size):
        for j in range(0, w - block_size, block_size):
            block = direction[i:i+block_size, j:j+block_size]
            # Dominant direction in this block
            directions.append(np.median(block))
    
    # 4. Return the variance of directions across the image
    # High variance indicates inconsistent lighting (potential tampering)
    return np.var(directions)
