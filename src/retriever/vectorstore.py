from pathlib import Path
import numpy as np
import json
import faiss
from sentence_transformers import SentenceTransformer

client = SentenceTransformer('all-MiniLM-L6-v2')

class VectorStore:
    def __init__(self, index_path = "data/embedding/schema.index", metadata_path = "data/embedding/metadata.json"):
        root = Path(__file__).resolve().parents[2]
        self.index_path = root/index_path
        self.metadata_path = root/metadata_path
        
        self.index = None
        self.metadata = None
    
    def build(self, chunks):
        """
        chunks: list of text strings
        """
        matrix = client.encode(
            chunks,
            convert_to_numpy = True,
            normalize_embeddings = True
        ).astype("float32")
        
        

        index = faiss.IndexFlatL2(matrix.shape[1])
        index.add(matrix)

        self.index_path.parent.mkdir(parents=True, exist_ok=True)
        faiss.write_index(index, str(self.index_path))

        metadata = {str(i): chunks[i] for i in range(len(chunks))}
        with open(self.metadata_path, "w") as f:
            json.dump(metadata, f, indent = 2)
        
        print("Vector Store built and saved.")
    
    def load(self):
        if not self.index_path.exists() or not self.metadata_path.exists():
            print("Index not found, building new Vector Store")
            return False
        self.index = faiss.read_index(str(self.index_path))
        with open(self.metadata_path) as f:
            self.metadata = json.load(f)
        
        print("Vector Store loaded.")
        return True
    
    def get_chunk(self, idx):
        return self.metadata[str(idx)]
