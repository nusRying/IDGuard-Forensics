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

The engine runs a parallel pipeline of 5 specialized filters, each targeting a specific fraud vector:

| Filter | Methodology | Target |
| :--- | :--- | :--- |
| **Digital Screen** | 2D Fast Fourier Transform (FFT) | Detects Moiré patterns and pixel-grid artifacts from monitors. |
| **Print Media** | Local Binary Patterns (LBP) | Identifies halftone patterns and inkjet/laser texture signatures. |
| **Tamper Detection** | Error Level Analysis (ELA) | Highlights inconsistent JPEG compression blocks from digital editing. |
| **AI Alteration** | PRNU + Frequency Analysis | Detects GAN-generated artifacts and sensor noise inconsistencies. |
| **Live Interaction** | YOLOv8 Object Detection | Verifies physical handling (hands/persons) to ensure real-time capture. |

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

Every camera sensor and lighting environment is different. If you encounter false positives, adjust the sensitivity in `app/core/config.py`:

```python
# app/core/config.py
SCREEN_ENERGY_MULTIPLIER = 400  # Adjust for digital screen sensitivity
PRINT_MAX_HIST_MULTIPLIER = 40   # Adjust for print artifact detection
```

You can use the diagnostic tool to analyze your dataset:
```bash
python scripts/calibrate.py --input path/to/your/images
```

---

## 📞 Support & Documentation

For enterprise integration or custom model training, contact the developer at [nusRying](https://github.com/nusRying).

*Disclaimer: This tool is intended for research and supplementary verification. It should not be used as the sole decision-maker for legal identity verification.*
