import os
import shutil
from pathlib import Path

def clear_facenet_cache():
    home = Path.home()
    cache_dirs = [
        home / ".cache" / "torch" / "checkpoints",
        home / ".cache" / "facenet_pytorch" / "models"
    ]
    for cache_dir in cache_dirs:
        if cache_dir.exists() and cache_dir.is_dir():
            print(f"Deleting cache directory: {cache_dir}")
            shutil.rmtree(cache_dir)
        else:
            print(f"Cache directory not found: {cache_dir}")

if __name__ == "__main__":
    clear_facenet_cache()
