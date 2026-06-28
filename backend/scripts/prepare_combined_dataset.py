import os
import shutil
from pathlib import Path

def main():
    backend_dir = Path(__file__).resolve().parent.parent
    data_dir = backend_dir / "data"
    plantvillage_dir = data_dir / "plantvillage"
    plantdoc_dir = data_dir / "PlantDoc-Dataset-master"
    combined_dir = data_dir / "tomato_combined"

    if not plantvillage_dir.exists():
        print(f"Error: PlantVillage dataset not found at {plantvillage_dir}")
        return

    if not plantdoc_dir.exists():
        print(f"Error: PlantDoc dataset not found at {plantdoc_dir}")
        return

    # Delete combined folder if exists to start fresh
    if combined_dir.exists():
        print("Cleaning up existing combined dataset folder...")
        shutil.rmtree(str(combined_dir), ignore_errors=True)

    combined_dir.mkdir(parents=True, exist_ok=True)

    # 1. Copy PlantVillage Tomato folders to Combined folder
    print("Copying PlantVillage tomato folders...")
    for folder in plantvillage_dir.iterdir():
        if folder.is_dir() and "Tomato" in folder.name:
            target_folder = combined_dir / folder.name
            shutil.copytree(str(folder), str(target_folder))
            print(f"  Copied {folder.name} ({len(list(folder.glob('*')))} images)")

    # 2. Map and copy PlantDoc Tomato folders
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
                target_folder = combined_dir / target_class_name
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

    # 3. Print final statistics
    print("\nFinal image counts in tomato_combined:")
    for folder in sorted(combined_dir.iterdir()):
        if folder.is_dir():
            print(f"  {folder.name}: {len(list(folder.glob('*')))} images")

if __name__ == "__main__":
    main()
