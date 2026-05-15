import os
import argparse
import pandas as pd
import numpy as np
import joblib
from PIL import Image
from tqdm import tqdm
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
from app.pipeline import process_image
import warnings

warnings.filterwarnings("ignore")

def extract_features(data_dir, label):
    """Extracts forensic features from a directory of images."""
    features = []
    image_files = [f for f in os.listdir(data_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
    
    print(f"Processing {label} samples in {data_dir}...")
    for filename in tqdm(image_files):
        try:
            path = os.path.join(data_dir, filename)
            image = Image.open(path).convert("RGB")
            
            # Use existing pipeline to get 5 core forensic features
            res = process_image(image)
            
            features.append({
                "screen": res.takenFromScreen.percentageOfConfidence,
                "print": res.takenFromPrintPaper.percentageOfConfidence,
                "tamper": res.strangeElementsSuperimposed.percentageOfConfidence,
                "ai": res.alteredByAi.percentageOfConfidence,
                "real_life": res.takenInRealLife.percentageOfConfidence,
                "label": 1 if label == "genuine" else 0
            })
        except Exception as e:
            pass
            
    return features

def train_model(genuine_dir, spoof_dir, output_model="app/models/classifier.pkl"):
    """Trains a Random Forest classifier on forensic features."""
    
    # 1. Feature Extraction
    genuine_features = extract_features(genuine_dir, "genuine")
    spoof_features = extract_features(spoof_dir, "spoof")
    
    df = pd.DataFrame(genuine_features + spoof_features)
    
    if df.empty:
        print("No data found to train.")
        return

    X = df.drop(columns=["label"])
    y = df["label"]

    print(f"\n📊 Training on {len(df)} samples ({len(genuine_features)} genuine, {len(spoof_features)} spoof)...")

    # 2. Train/Test Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 3. Model Training (Random Forest is robust for small-medium tabular data)
    clf = RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42)
    clf.fit(X_train, y_train)

    # 4. Evaluation
    y_pred = clf.predict(X_test)
    print("\n✅ Training Complete. Evaluation Results:")
    print(classification_report(y_test, y_pred))
    
    # 5. Save Model
    os.makedirs(os.path.dirname(output_model), exist_ok=True)
    joblib.dump(clf, output_model)
    print(f"\n🚀 Model saved to {output_model}. The API will now use this for overall scores.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="IDGuard Forensics ML Training Tool")
    parser.add_argument("--genuine", required=True, help="Path to directory with genuine IDs")
    parser.add_argument("--spoof", required=True, help="Path to directory with spoof/fraud IDs")
    parser.add_argument("--out", default="app/models/classifier.pkl", help="Output path for .pkl model")
    
    args = parser.parse_args()
    train_model(args.genuine, args.spoof, args.out)
