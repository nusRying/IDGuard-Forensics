from PIL import Image
from app.schemas import VerificationResponse, ConfidenceResult
from app.filters.screen_detector import detect_screen
from app.filters.print_detector import detect_print
from app.filters.tamper_detector import detect_tampering
from app.filters.ai_alteration_detector import detect_ai_alteration
from app.filters.real_life_detector import detect_real_life

import os
import joblib
from app.core.config import TRUST_THRESHOLD_HIGH, TRUST_THRESHOLD_MEDIUM

# Load ML Classifier if exists
MODEL_PATH = os.path.join("app", "models", "classifier.pkl")
clf = None
if os.path.exists(MODEL_PATH):
    try:
        clf = joblib.load(MODEL_PATH)
    except:
        clf = None

def process_image(image: Image.Image) -> VerificationResponse:
    # 1. Run each forensic filter
    screen_score = detect_screen(image)
    print_score = detect_print(image)
    tamper_score = detect_tampering(image)
    ai_score = detect_ai_alteration(image)
    real_life_score = detect_real_life(image)
    
    # 2. Calculate Overall Trust Score
    if clf:
        # Use Trained ML Model
        features = [[screen_score, print_score, tamper_score, ai_score, real_life_score]]
        trust_prob = clf.predict_proba(features)[0][1] # Probability of "Genuine" (label 1)
        overall_score = int(trust_prob * 100)
    else:
        # Fallback to Calibrated Heuristic
        # Negative weights for fraud indicators, positive for life indicators
        penalty = (screen_score * 0.3 + print_score * 0.2 + tamper_score * 0.3 + ai_score * 0.2)
        bonus = (real_life_score * 0.2)
        overall_score = int(max(0, min(100, (100 - penalty + bonus))))

    # 3. Determine Status
    if overall_score >= TRUST_THRESHOLD_HIGH:
        status = "PASS"
    elif overall_score >= TRUST_THRESHOLD_MEDIUM:
        status = "REVIEW"
    else:
        status = "FAIL"
    
    return VerificationResponse(
        overallTrustScore=overall_score,
        status=status,
        takenFromScreen=ConfidenceResult(percentageOfConfidence=screen_score),
        takenFromPrintPaper=ConfidenceResult(percentageOfConfidence=print_score),
        strangeElementsSuperimposed=ConfidenceResult(percentageOfConfidence=tamper_score),
        alteredByAi=ConfidenceResult(percentageOfConfidence=ai_score),
        takenInRealLife=ConfidenceResult(percentageOfConfidence=real_life_score)
    )
