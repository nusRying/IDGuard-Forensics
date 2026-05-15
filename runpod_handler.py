import runpod
from app.pipeline import process_image
from PIL import Image
import io
import base64

def handler(job):
    """
    RunPod Serverless handler.
    Expected input: {"image": "base64_string"} or {"images": ["base64_1", "base64_2"]}
    """
    job_input = job['input']
    
    if 'image' in job_input:
        images_data = [job_input['image']]
    elif 'images' in job_input:
        images_data = job_input['images']
    else:
        return {"error": "No image data provided"}

    results = []
    for img_b64 in images_data:
        try:
            # Decode base64
            img_bytes = base64.b64decode(img_b64)
            image = Image.open(io.BytesIO(img_bytes)).convert("RGB")
            
            # Process
            result = process_image(image)
            results.append(result.model_dump())
        except Exception as e:
            results.append({"error": str(e)})

    return {"results": results}

if __name__ == "__main__":
    runpod.serverless.start({"handler": handler})
