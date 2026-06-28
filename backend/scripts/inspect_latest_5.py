import os
import sys
from pathlib import Path
from io import BytesIO
from PIL import Image

sys.path.insert(0, r"c:\Users\Radwan\Desktop\Plant_disesase\plantify-main\plantify-clean-main\backend")

from app.core.config import get_settings
from app.services.ai_service import AIService

def main():
    settings = get_settings()
    ai_service = AIService(model_path=settings.model_path, labels_path=settings.labels_path)
    
    scan_dir = Path(r"c:\Users\Radwan\Desktop\Plant_disesase\plantify-main\plantify-clean-main\backend\data\scan_images")
    if not scan_dir.exists():
        print(f"Scan directory not found at {scan_dir}")
        return
        
    files = [f for f in scan_dir.iterdir() if f.is_file() and f.suffix == ".bin" and f.stat().st_size > 1024]
    files.sort(key=lambda x: x.stat().st_mtime, reverse=True)
    
    print(f"Latest 5 uploaded valid images detailed stats:")
    for f in files[:5]:
        image_bytes = f.read_bytes()
        try:
            # Predict
            result = ai_service.predict(image_bytes)
            plant_stats = ai_service._plant_likelihood(image_bytes)
            print(f"File: {f.name} | Size: {f.stat().st_size}B")
            print(f"  IsPlant: {result['is_plant']} | Score: {result['plant_score']:.4f}")
            print(f"  Stats: {plant_stats}")
            print(f"  Conf: {result['confidence']:.4f} | Label: {result['label']}")
        except Exception as e:
            print(f"File: {f.name} | Error: {e}")

if __name__ == "__main__":
    main()
