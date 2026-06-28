import json
from pathlib import Path

def main():
    backend_dir = Path(__file__).resolve().parent.parent
    classes_path = backend_dir / "model" / "classes.json"
    dataset_path = backend_dir / "data" / "plantvillage"

    if not classes_path.exists():
        print("classes.json not found")
        return
    if not dataset_path.exists():
        print("dataset directory not found")
        return

    # Load classes.json
    with open(classes_path, "r", encoding="utf-8") as f:
        classes_json = json.load(f)

    # Get sorted folder names
    folders = set([d.name for d in dataset_path.iterdir() if d.is_dir()])

    print(f"Number of classes in JSON: {len(classes_json)}")
    print(f"Number of folders in dataset: {len(folders)}")

    mismatch = False
    for json_cls in classes_json:
        if json_cls not in folders:
            print(f"Mismatch: Class '{json_cls}' in classes.json does not exist as a folder in dataset.")
            mismatch = True

    if not mismatch:
        print("Success! All classes in classes.json match folders in dataset.")

if __name__ == "__main__":
    main()
