import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'backend'))

from app.services.ai_service import AIService

image_dir = Path('backend/data/scan_images')
for p in sorted(image_dir.glob('*.bin')):
    if p.stat().st_size < 100:
        continue
    try:
        bytes_data = p.read_bytes()
        stats = AIService._plant_likelihood(bytes_data)
        print(f"{p.name}: plant_score={stats['plant_score']:.4f}, vegetation={stats['vegetation_ratio']:.4f}, red={stats['tomato_red_ratio']:.4f}")
    except Exception as e:
        print(f"Error on {p.name}: {e}")
