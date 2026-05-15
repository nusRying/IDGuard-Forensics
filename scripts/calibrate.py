import os
import argparse
import pandas as pd
from PIL import Image
from tqdm import tqdm
from app.pipeline import process_image
import torch

def calibrate(data_dir):
    """
    Runs the verification pipeline against a directory of images
    and saves the results for threshold analysis.
    """
    results = []
    image_files = [f for f in os.listdir(data_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
    
    print(f"Starting calibration on {len(image_files)} images...")
    
    for filename in tqdm(image_files):
        try:
            path = os.path.join(data_dir, filename)
            image = Image.open(path).convert("RGB")
            
            # Run pipeline
            verify_result = process_image(image)
            
            # Store results
            row = {
                "filename": filename,
                "screen": verify_result.takenFromScreen.percentageOfConfidence,
                "print": verify_result.takenFromPrintPaper.percentageOfConfidence,
                "tamper": verify_result.strangeElementsSuperimposed.percentageOfConfidence,
                "ai": verify_result.alteredByAi.percentageOfConfidence,
                "real_life": verify_result.takenInRealLife.percentageOfConfidence
            }
            results.append(row)
        except Exception as e:
            print(f"Error processing {filename}: {e}")

    # Create DataFrame and save
    df = pd.DataFrame(results)
    output_path = "calibration_report.csv"
    df.to_csv(output_path, index=False)
    
    print(f"\nCalibration complete. Report saved to {output_path}")
    print("\nScore Statistics:")
    print(df.describe())

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="ID Verification Calibration Script")
    parser.add_argument("dir", help="Directory containing test images")
    args = parser.parse_args()
    
    calibrate(args.dir)
