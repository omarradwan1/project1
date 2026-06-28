import os
import random
import sys
from pathlib import Path

# Add backend directory to sys.path
SCRIPT_DIR = Path(__file__).resolve().parent
BACKEND_DIR = SCRIPT_DIR.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.core.config import get_settings
from app.services.ai_service import AIService

def test_class(ai_service, class_name):
    class_dir = BACKEND_DIR / "data" / "plantvillage" / class_name
    if not class_dir.exists():
        print(f"Directory {class_dir} does not exist.")
        return
        
    images = list(class_dir.glob("*.JPG")) + list(class_dir.glob("*.jpg")) + list(class_dir.glob("*.jpeg"))
    if not images:
        print(f"No images found in {class_name}")
        return
        
    print(f"\n--- Testing {len(images)} images of {class_name} (Sample 5) ---")
    sampled = random.sample(images, min(5, len(images)))
    correct = 0
    
    for img_path in sampled:
        image_bytes = img_path.read_bytes()
        result = ai_service.predict(image_bytes)
        pred_label = result["label"]
        print(f"Image: {img_path.name} -> Predicted: {pred_label} (Conf: {result['confidence']:.4f})")
        if pred_label == class_name:
            correct += 1
            
    print(f"Accuracy on sample: {correct}/{len(sampled)}")

def main():
    settings = get_settings()
    ai_service = AIService(model_path=settings.model_path, labels_path=settings.labels_path)
    
    test_class(ai_service, "Tomato___Early_blight")
    test_class(ai_service, "Tomato___Late_blight")

if __name__ == "__main__":
    main()
