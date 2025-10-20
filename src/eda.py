import os 

def ensure_folders():
    for folder in ["data/raw", "data/processed", "data/output"]:
        os.makedirs(folder, exist_ok=True)