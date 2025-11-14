from src.ingestion.loader import load_data
from src.ingestion.preprocesser import build_table_document, group_by_table
from pathlib import Path
import json

def chunk_document():
    """
    Fully preprocesses schema into RAG-ready documents.
    Steps:
    1. Load metadata JSON
    2. Group columns by table
    3. Build one document per table
    4. Save output to /data/processed/schema_docs.json
    """
    rows = load_data()
    tables = group_by_table(rows)
    chunks = []
    for table_name, columns in tables.items():
        doc = build_table_document(table_name, columns)
        chunks.append(doc)
    
    root = Path(__file__).resolve().parents[2]
    output_path = root/"data"/"processed"/"schema_docs.json"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w") as f:
        json.dump(chunks,f,indent=2)
    
    return chunks

if __name__ == "__main__":
    chunks = chunk_document()
    print("Generated Chunks:", len(chunks))