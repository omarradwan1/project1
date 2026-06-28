import shutil
from pathlib import Path

def main():
    backend_dir = Path(__file__).resolve().parent.parent
    data_dir = backend_dir / "data"
    source_dir = data_dir / "plantvillage"
    target_dir = data_dir / "plantvillage_mini"

    if not source_dir.exists():
        print(f"Source dataset not found at {source_dir}")
        return

    if target_dir.exists():
        shutil.rmtree(str(target_dir), ignore_errors=True)

    target_dir.mkdir(parents=True, exist_ok=True)
    images_per_class = 20

    print("Creating plantvillage_mini dataset with 20 images per class...")
    
    for class_folder in source_dir.iterdir():
        if class_folder.is_dir():
            target_class_folder = target_dir / class_folder.name
            target_class_folder.mkdir(parents=True, exist_ok=True)
            
            # Get all images in the folder
            images = [f for f in class_folder.iterdir() if f.is_file() and f.suffix.lower() in {'.jpg', '.jpeg', '.png', '.webp'}]
            
            # Copy the first images_per_class images
            for img in images[:images_per_class]:
                shutil.copy2(str(img), str(target_class_folder / img.name))
                
    print(f"Mini dataset successfully created at {target_dir}")

if __name__ == "__main__":
    main()
