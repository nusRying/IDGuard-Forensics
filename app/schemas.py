from pydantic import BaseModel
from typing import List, Optional

class ConfidenceResult(BaseModel):
    percentageOfConfidence: int

class VerificationResponse(BaseModel):
    overallTrustScore: int
    status: str  # e.g., "PASS", "FAIL", "REVIEW"
    takenFromScreen: ConfidenceResult
    takenFromPrintPaper: ConfidenceResult
    strangeElementsSuperimposed: ConfidenceResult
    alteredByAi: ConfidenceResult
    takenInRealLife: ConfidenceResult

class BulkVerificationResponse(BaseModel):
    results: List[VerificationResponse]
