import os
import shutil
import subprocess
import sys
from pathlib import Path

def main():
    backend_dir = Path(__file__).resolve().parent.parent
    data_dir = backend_dir / "data"
    repo_dir = data_dir / "plantvillage_repo"
    target_dir = data_dir / "plantvillage"

    # 1. Check if target directory already exists
    if target_dir.exists() and any(target_dir.iterdir()):
        print(f"Dataset already exists at {target_dir} and is not empty. Skipping download.")
        return

    data_dir.mkdir(parents=True, exist_ok=True)

    print("Step 1: Cloning PlantVillage-Dataset repository metadata using sparse checkout...")
    try:
        # Clone with --no-checkout and --depth 1 to minimize size and history
        subprocess.run(
            ["git", "clone", "--depth", "1", "--no-checkout", "https://github.com/spMohanty/PlantVillage-Dataset.git", str(repo_dir)],
            check=True
        )
        
        print("Step 2: Configuring sparse-checkout for 'raw/color'...")
        # Set sparse checkout directory
        subprocess.run(
            ["git", "-C", str(repo_dir), "sparse-checkout", "set", "raw/color"],
            check=True
        )
        
        print("Step 3: Checking out the files (this may take a few minutes depending on your connection speed)...")
        subprocess.run(
            ["git", "-C", str(repo_dir), "checkout"],
            check=True
        )
        
        print("Step 4: Moving color dataset to the final location...")
        color_dir = repo_dir / "raw" / "color"
        if color_dir.exists():
            # If target_dir exists but is empty, remove it first
            if target_dir.exists():
                shutil.rmtree(str(target_dir), ignore_errors=True)
            shutil.move(str(color_dir), str(target_dir))
            print(f"Dataset successfully moved to {target_dir}")
        else:
            raise FileNotFoundError("Could not find the 'raw/color' directory in the cloned repository.")
            
    except Exception as e:
        print(f"Error occurred during download: {e}", file=sys.stderr)
        # Cleanup target if failed
        if target_dir.exists():
            shutil.rmtree(str(target_dir), ignore_errors=True)
        return
    finally:
        # Cleanup the temporary repo directory
        if repo_dir.exists():
            print("Step 5: Cleaning up temporary repository files...")
            
            # Helper to handle read-only files on Windows
            def onerror(func, path, exc_info):
                import stat
                if not os.access(path, os.W_OK):
                    os.chmod(path, stat.S_IWUSR)
                    func(path)
                else:
                    raise
            
            shutil.rmtree(str(repo_dir), onerror=onerror)
            print("Cleanup completed.")
            
    print("Success! Dataset downloaded and prepared successfully.")

if __name__ == "__main__":
    main()
