# IDGuard Forensics API

An advanced, ensemble-based forensic API for detecting ID document spoofing and tampering. This service combines deep learning and traditional computer vision to identify high-fidelity fraud attempts.

## 🛡️ Forensic Engine Filters

The engine utilizes five specialized filters to verify authenticity:

1. **Digital Screen Detector**: FFT-based magnitude spectrum analysis to detect Moiré patterns and pixel-grid artifacts.
2. **Print Artifact Detector**: Local Binary Pattern (LBP) texture analysis to identify halftone printing patterns typical of paper-printed documents.
3. **Tamper Detector**: Ensemble of Error Level Analysis (ELA), Global Illumination Consistency, and OCR structural alignment.
4. **AI Alteration Detector**: Frequency domain analysis paired with PRNU (Photo Response Non-Uniformity) sensor noise consistency.
5. **Real-Life Interaction**: YOLOv8-powered presence detection (hands, persons) to ensure the document is being handled in real-time.

## 💎 Glassmorphic Dashboard

A modern, high-performance dashboard built with **React, Vite, and Framer Motion**. Features real-time scanning feedback and detailed forensic integrity reports.

## 🚀 Getting Started

### Backend (FastAPI)
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the server:
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000
   ```

### Frontend (React)
1. Install dependencies:
   ```bash
   cd frontend
   npm install
   ```
2. Run development server:
   ```bash
   npm run dev
   ```

## 📈 Calibration

To adjust the forensic sensitivity for your specific hardware/environment, use the diagnostic script:
```bash
python scripts/calibrate.py --input path/to/dataset
```
Thresholds can be tuned in `app/core/config.py`.

## 📜 License
Proprietary / Research Use Only.
