import os
import sys
from pathlib import Path

# Add backend directory to sys.path
SCRIPT_DIR = Path(__file__).resolve().parent
BACKEND_DIR = SCRIPT_DIR.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.core.config import get_settings
from app.services.ai_service import AIService

def main():
    settings = get_settings()
    
    # Initialize the AIService
    ai_service = AIService(model_path=settings.model_path, labels_path=settings.labels_path)
    
    # Find the most recently modified file in backend/data/scan_images
    scan_dir = BACKEND_DIR / "data" / "scan_images"
    if not scan_dir.exists():
        print(f"Scan directory not found at {scan_dir}")
        return
        
    files = [f for f in scan_dir.iterdir() if f.is_file() and f.suffix == ".bin"]
    if not files:
        print("No scan files found.")
        return
        
    # Sort files by modification time (most recent first)
    files.sort(key=lambda x: x.stat().st_mtime, reverse=True)
    
    latest_file = files[0]
    print(f"Inspecting prediction for the latest file: {latest_file.name} (Size: {latest_file.stat().st_size} bytes)")
    
    image_bytes = latest_file.read_bytes()
    
    # Run the prediction
    result = ai_service.predict(image_bytes)
    
    print("\n--- Prediction Output ---")
    print(f"Predicted Class: {result['label']}")
    print(f"Calibrated Confidence: {result['confidence']:.4f}")
    print(f"Raw Confidence: {result['raw_confidence']:.4f}")
    print(f"Is Plant: {result['is_plant']}")
    print(f"Plant Score: {result['plant_score']:.4f}")
    
    print("\n--- Top Predictions ---")
    for pred in result['top_predictions']:
        print(f"Class: {pred['label']} | Confidence: {pred['confidence']:.4f}")

if __name__ == "__main__":
    main()
