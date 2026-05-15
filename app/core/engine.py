import torch
from ultralytics import YOLO
import threading

class ModelEngine:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super(ModelEngine, cls).__new__(cls)
                cls._instance._initialized = False
            return cls._instance

    def __init__(self):
        if self._initialized:
            return
        
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.models = {}
        self._initialized = True
        print(f"ModelEngine initialized using device: {self.device}")

    def get_model(self, model_name: str):
        """Lazy loads a model and caches it."""
        if model_name not in self.models:
            if model_name == "yolo_id":
                self.models[model_name] = YOLO("yolov8n.pt").to(self.device)
            elif model_name == "ocr_reader":
                import easyocr
                self.models[model_name] = easyocr.Reader(['en'], gpu=torch.cuda.is_available())
        return self.models.get(model_name)

    def clear_cache(self):
        """Clears models from GPU memory."""
        self.models.clear()
        if self.device == "cuda":
            torch.cuda.empty_cache()

# Global engine instance
engine = ModelEngine()
