from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from app.schemas import VerificationResponse, BulkVerificationResponse
from app.pipeline import process_image
import io
from PIL import Image
import logging

# Configure logging to a file
logging.basicConfig(
    filename="app_debug.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

app = FastAPI(title="ID Verification API", description="AI-based ID document authenticity verification")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict this to your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "ID Verification API is running"}

@app.post("/verify", response_model=VerificationResponse)
async def verify_id(file: UploadFile = File(...)):
    try:
        # Robust content type check
        is_image = False
        if file.content_type and file.content_type.startswith("image/"):
            is_image = True
        elif file.filename and file.filename.lower().endswith((".jpg", ".jpeg", ".png")):
            is_image = True
            
        if not is_image:
            raise HTTPException(status_code=400, detail="File must be an image")
        
        contents = await file.read()
        image = Image.open(io.BytesIO(contents)).convert("RGB")
        
        result = process_image(image)
        return result
    except Exception as e:
        logger.exception("Error during verification")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/verify-bulk", response_model=BulkVerificationResponse)
async def verify_id_bulk(files: List[UploadFile] = File(...)):
    results = []
    for file in files:
        if not file.content_type.startswith("image/"):
            continue
        
        contents = await file.read()
        image = Image.open(io.BytesIO(contents))
        
        result = process_image(image)
        results.append(result)
    
    return BulkVerificationResponse(results=results)
