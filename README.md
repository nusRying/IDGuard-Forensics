# 🛡️ IDGuard Forensics: AI-Powered ID Authenticity Engine

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)](https://reactjs.org)
[![YOLOv8](https://img.shields.io/badge/YOLOv8-00FFAA?style=for-the-badge&logo=ultralytics)](https://ultralytics.com)
[![License: Proprietary](https://img.shields.io/badge/License-Proprietary-red?style=for-the-badge)](LICENSE)

**IDGuard Forensics** is a production-grade, ensemble-based computer vision API designed to detect high-fidelity ID document fraud. It combines deep learning (YOLOv8, OCR) with traditional frequency-domain forensics to identify digital spoofs, printed replicas, and structural tampering.

---

## 📺 Dashboard Preview

### Real-Time Forensic Visualization
The dashboard provides a professional, "glassmorphic" interface for immediate integrity analysis.

![Dashboard Overview](docs/dashboard.png)

### Comprehensive Integrity Report
Detailed breakdowns for every forensic marker, providing a transparent trust score.

![Integrity Report](docs/report.png)

---

## 🧠 The Forensic Ensemble

The engine runs a parallel pipeline of 5 specialized filters. You can choose between two decision-making modes:

1.  **Heuristic Mode (Default)**: Uses calibrated manual weights in `app/core/config.py`.
2.  **ML Classifier Mode**: Uses a trained Random Forest model to predict the probability of authenticity based on filter outputs.

---

## 🎓 Training Your Own Model (Hybrid Intelligence)

You can improve the decision logic by training a custom classifier on your own dataset (folders of `genuine` and `spoof` images). This can be done via the CLI or directly in the Dashboard.

### Via Dashboard UI (Recommended)
1. Open the dashboard (`http://localhost:5173`) and navigate to the **Settings & Training** tab.
2. Under "Train Custom Classifier", input the local paths to your `Genuine` and `Spoof` image folders.
3. Click **Train & Deploy Model**. The UI will display a success message and update the Model Status indicator once the Random Forest model is active.

### Via CLI
```bash
python -m scripts.train --genuine path/to/genuine --spoof path/to/spoof
```

### Deployment
Once trained, a `classifier.pkl` is saved in `app/models/`. The API will automatically detect this file and switch from heuristic weighting to ML-based trust scoring.

---

## 🛠️ Tech Stack

- **Backend**: Python 3.10+, FastAPI, OpenCV, Scikit-Image, Ultralytics (YOLOv8), EasyOCR.
- **Frontend**: Vite, React, TypeScript, Framer Motion (Animations), Lucide-React (Icons).
- **Deployment**: Docker, RunPod Serverless Support.

---

## 🚀 Installation & Setup

### 1. Prerequisites
- NVIDIA GPU (Recommended for YOLO/OCR inference)
- Python 3.10+
- Node.js 18+

### 2. Backend Setup
```bash
# Clone the repository
git clone https://github.com/nusRying/IDGuard-Forensics.git
cd IDGuard-Forensics

# Create environment
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt

# Start the API
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### 3. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

---

## 📈 Calibration & Tuning

Every camera sensor and lighting environment is different. If you encounter false positives, you can auto-tune the sensitivity thresholds against a folder of genuine IDs.

### Via Dashboard UI (Recommended)
1. Navigate to the **Settings & Training** tab in the dashboard.
2. Enter the local path to a folder containing genuine, high-quality ID images under "Auto Calibration".
3. Click **Run Auto-Calibration**. The backend will analyze the images, determine the optimal thresholds for your specific hardware, and instantly update the `app/core/config.py` file. The new multipliers will appear on screen.

### Via CLI
You can use the diagnostic tool to analyze your dataset:
```bash
python scripts/calibrate.py --input path/to/your/images --tune
```
(Note: Omitting `--tune` will just run a diagnostic without overwriting settings).

### Manual Tuning
If you prefer manual control, adjust the constants in `app/core/config.py`:
```python
# app/core/config.py
SCREEN_ENERGY_MULTIPLIER = 400  # Adjust for digital screen sensitivity
PRINT_MAX_HIST_MULTIPLIER = 40   # Adjust for print artifact detection
```

---

## 📞 Support & Documentation

For enterprise integration or custom model training, contact the developer at [nusRying](https://github.com/nusRying).

*Disclaimer: This tool is intended for research and supplementary verification. It should not be used as the sole decision-maker for legal identity verification.*
