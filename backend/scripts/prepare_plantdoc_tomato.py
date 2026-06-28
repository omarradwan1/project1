import os
import shutil
from pathlib import Path

def main():
    backend_dir = Path(__file__).resolve().parent.parent
    data_dir = backend_dir / "data"
    plantdoc_dir = data_dir / "PlantDoc-Dataset-master"
    tomato_plantdoc_dir = data_dir / "tomato_plantdoc"

    if not plantdoc_dir.exists():
        print(f"Error: PlantDoc dataset not found at {plantdoc_dir}")
        return

    # Delete tomato_plantdoc folder if exists to start fresh
    if tomato_plantdoc_dir.exists():
        print("Cleaning up existing tomato_plantdoc dataset folder...")
        shutil.rmtree(str(tomato_plantdoc_dir), ignore_errors=True)

    tomato_plantdoc_dir.mkdir(parents=True, exist_ok=True)

    mapping = {
        "Tomato Early blight leaf": "Tomato___Early_blight",
        "Tomato Septoria leaf spot": "Tomato___Septoria_leaf_spot",
        "Tomato leaf": "Tomato___healthy",
        "Tomato leaf bacterial spot": "Tomato___Bacterial_spot",
        "Tomato leaf late blight": "Tomato___Late_blight",
        "Tomato leaf mosaic virus": "Tomato___Tomato_mosaic_virus",
        "Tomato leaf yellow virus": "Tomato___Tomato_Yellow_Leaf_Curl_Virus",
        "Tomato mold leaf": "Tomato___Leaf_Mold",
        "Tomato two spotted spider mites leaf": "Tomato___Spider_mites Two-spotted_spider_mite"
    }

    print("\nCopying and merging PlantDoc tomato images...")
    for split in ["train", "test"]:
        split_dir = plantdoc_dir / split
        if not split_dir.exists():
            continue
        
        for folder in split_dir.iterdir():
            if folder.is_dir() and folder.name in mapping:
                target_class_name = mapping[folder.name]
                target_folder = tomato_plantdoc_dir / target_class_name
                target_folder.mkdir(parents=True, exist_ok=True)
                
                # Copy images
                count = 0
                for img in folder.iterdir():
                    if img.is_file() and img.suffix.lower() in {'.jpg', '.jpeg', '.png', '.webp'}:
                        # Rename using sequential count to avoid long Windows paths
                        dest_name = f"plantdoc_{split}_{count}{img.suffix.lower()}"
                        shutil.copy2(str(img), str(target_folder / dest_name))
                        count += 1
                print(f"  Merged PlantDoc {split}/{folder.name} -> {target_class_name} ({count} images)")

    # Print final statistics
    print("\nFinal image counts in tomato_plantdoc:")
    for folder in sorted(tomato_plantdoc_dir.iterdir()):
        if folder.is_dir():
            print(f"  {folder.name}: {len(list(folder.glob('*')))} images")

if __name__ == "__main__":
    main()
