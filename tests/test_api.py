from fastapi.testclient import TestClient
from app.main import app
import io
from PIL import Image

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "ID Verification API is running"}

def test_verify_endpoint_schema():
    # Create a dummy image
    img = Image.new('RGB', (100, 100), color = 'red')
    img_byte_arr = io.BytesIO()
    img.save(img_byte_arr, format='JPEG')
    img_byte_arr = img_byte_arr.getvalue()

    response = client.post(
        "/verify",
        files={"file": ("test.jpg", img_byte_arr, "image/jpeg")}
    )
    
    assert response.status_code == 200
    data = response.json()
    
    # Check for all required keys
    expected_keys = [
        "takenFromScreen",
        "takenFromPrintPaper",
        "strangeElementsSuperimposed",
        "alteredByAi",
        "takenInRealLife"
    ]
    for key in expected_keys:
        assert key in data
        assert "percentageOfConfidence" in data[key]
        assert isinstance(data[key]["percentageOfConfidence"], int)

def test_verify_bulk_endpoint_schema():
    # Create two dummy images
    img1 = Image.new('RGB', (100, 100), color = 'red')
    img2 = Image.new('RGB', (100, 100), color = 'blue')
    
    images = []
    for img in [img1, img2]:
        img_byte_arr = io.BytesIO()
        img.save(img_byte_arr, format='JPEG')
        images.append(("files", ("test.jpg", img_byte_arr.getvalue(), "image/jpeg")))

    response = client.post("/verify-bulk", files=images)
    
    assert response.status_code == 200
    data = response.json()
    assert "results" in data
    assert len(data["results"]) == 2
