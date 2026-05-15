from PIL import Image
from app.schemas import VerificationResponse, ConfidenceResult
from app.filters.screen_detector import detect_screen
from app.filters.print_detector import detect_print
from app.filters.tamper_detector import detect_tampering
from app.filters.ai_alteration_detector import detect_ai_alteration
from app.filters.real_life_detector import detect_real_life

def process_image(image: Image.Image) -> VerificationResponse:
    # Run each filter
    screen_score = detect_screen(image)
    print_score = detect_print(image)
    tamper_score = detect_tampering(image)
    ai_score = detect_ai_alteration(image)
    real_life_score = detect_real_life(image)
    
    return VerificationResponse(
        takenFromScreen=ConfidenceResult(percentageOfConfidence=screen_score),
        takenFromPrintPaper=ConfidenceResult(percentageOfConfidence=print_score),
        strangeElementsSuperimposed=ConfidenceResult(percentageOfConfidence=tamper_score),
        alteredByAi=ConfidenceResult(percentageOfConfidence=ai_score),
        takenInRealLife=ConfidenceResult(percentageOfConfidence=real_life_score)
    )
