# currently building for json file with structure

import json
from pathlib import Path

def find_project_root():
    return Path(__file__).resolve().parents[3]

def load_data():
    """
    Loads the raw SQLite Schema metadata JSON file
    The JSON structure is:
    {"<SQL Query>" : [rows ...]}
    """
    root = find_project_root()
    with open(f"{root}/text2sql/data/raw/db_sample_metadata.json") as f:
        data = json.load(f)
    
    rows = next(iter(data.values()))
    return rows



