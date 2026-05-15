import os
import re
from app.core import config
from scripts.calibrate import calibrate as run_calibration
from scripts.train import train_model as run_training

def get_current_settings():
    """Returns the current forensic thresholds and multipliers."""
    return {
        "SCREEN_ENERGY_MULTIPLIER": config.SCREEN_ENERGY_MULTIPLIER,
        "PRINT_MAX_HIST_MULTIPLIER": config.PRINT_MAX_HIST_MULTIPLIER,
        "TAMPER_ELA_MULTIPLIER": config.TAMPER_ELA_MULTIPLIER,
        "AI_FFT_MULTIPLIER": config.AI_FFT_MULTIPLIER,
        "MODEL_EXISTS": os.path.exists(os.path.join("app", "models", "classifier.pkl"))
    }

def calibrate_system(directory_path: str):
    """Triggers autonomous calibration on a local directory."""
    if not os.path.exists(directory_path):
        raise ValueError(f"Directory not found: {directory_path}")
    
    run_calibration(directory_path, auto_tune=True)
    return {"status": "success", "message": "Calibration completed and config updated."}

def train_system(genuine_dir: str, spoof_dir: str):
    """Triggers ML model training on local directories."""
    if not os.path.exists(genuine_dir) or not os.path.exists(spoof_dir):
        raise ValueError("One or more training directories not found.")
    
    run_training(genuine_dir, spoof_dir)
    return {"status": "success", "message": "ML Model trained and deployed."}
