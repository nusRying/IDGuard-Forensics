import os
import argparse
import pandas as pd
import numpy as np
from PIL import Image
from tqdm import tqdm
from app.pipeline import process_image
import torch
import re

def update_config(key, new_value):
    """Updates a specific key in app/core/config.py with a new value."""
    config_path = os.path.join("app", "core", "config.py")
    if not os.path.exists(config_path):
        return

    with open(config_path, "r") as f:
        content = f.read()

    # Use regex to find and replace the constant value at the start of the line
    pattern = rf"^({key}\s*=\s*)([\d.]+)"
    new_content = re.sub(pattern, rf"\g<1>{new_value}", content, flags=re.MULTILINE)

    with open(config_path, "w") as f:
        f.write(new_content)
    print(f"  [CONFIG UPDATED] {key} -> {new_value}")

def calibrate(data_dir, auto_tune=False):
    """
    Runs the verification pipeline against a directory of images
    and optionally tunes thresholds to eliminate false positives.
    """
    results = []
    image_files = [f for f in os.listdir(data_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
    
    if not image_files:
        print("No images found in directory.")
        return

    print(f"🔍 Analyzing {len(image_files)} baseline images...")
    
    for filename in tqdm(image_files):
        try:
            path = os.path.join(data_dir, filename)
            image = Image.open(path).convert("RGB")
            verify_result = process_image(image)
            
            results.append({
                "screen": verify_result.takenFromScreen.percentageOfConfidence,
                "print": verify_result.takenFromPrintPaper.percentageOfConfidence,
                "tamper": verify_result.strangeElementsSuperimposed.percentageOfConfidence,
                "ai": verify_result.alteredByAi.percentageOfConfidence
            })
        except Exception as e:
            print(f"Error processing {filename}: {e}")

    df = pd.DataFrame(results)
    
    print("\n📈 Baseline Forensic Profile:")
    stats = df.max()
    print(stats)

    if auto_tune:
        print("\n⚙️ Auto-Tuning Thresholds for your Environment...")
        
        # Logic: If a genuine image produced a score of X, we want to 
        # scale the multiplier so that X becomes a 'Safe' value (e.g., 10%)
        # Target = Score * (New_Multiplier / Old_Multiplier)
        # New_Multiplier = (Target / Score) * Old_Multiplier

        # Import current multipliers to calculate ratios
        from app.core import config

        def get_new_mult(current_max, current_mult, target=10):
            if current_max <= target: return current_mult
            return round(current_mult * (target / current_max), 2)

        new_screen = get_new_mult(stats['screen'], config.SCREEN_ENERGY_MULTIPLIER)
        new_print = get_new_mult(stats['print'], config.PRINT_MAX_HIST_MULTIPLIER)
        new_tamper = get_new_mult(stats['tamper'], config.TAMPER_ELA_MULTIPLIER)
        new_ai = get_new_mult(stats['ai'], config.AI_FFT_MULTIPLIER, target=15)

        update_config("SCREEN_ENERGY_MULTIPLIER", new_screen)
        update_config("PRINT_MAX_HIST_MULTIPLIER", new_print)
        update_config("TAMPER_ELA_MULTIPLIER", new_tamper)
        update_config("AI_FFT_MULTIPLIER", new_ai)

        print("\n✅ Auto-Tuning Complete. Your IDGuard instance is now calibrated to your camera.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Autonomous IDGuard Calibration Tool")
    parser.add_argument("dir", help="Directory containing GENUINE test images for baselining")
    parser.add_argument("--tune", action="store_true", help="Automatically update config.py based on findings")
    args = parser.parse_args()
    
    calibrate(args.dir, auto_tune=args.tune)
