import pandas as pd
from pathlib import Path

def load_data(file_path):
    df = pd.read_csv(file_path)
    print(f"Data Loaded: {df.shape} from {file_path}")
    return df
