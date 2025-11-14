from pathlib import Path
from openai import OpenAI
import numpy as np
import json
import faiss

client = OpenAI()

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
        embeddings = client.embeddings.create(
            model = "text-embedding-3-small",
            input = chunks
        ).data
        
        matrix = np.array([e.embedding for e in embeddings]).astype("float32")

        index = faiss.IndexFlatL2(matrix.shape[1])
        index.add(matrix)

        faiss.write_index(index, str(self.index_path))

        metadata = {i: chunks[i] for i in range(len(chunks))}
        with open(self.metadata_path, "w") as f:
            json.dump(metadata, f, indent = 2)
        
        print("Vector Store built and saved.")
    
    def load(self):
        self.index = faiss.read_index(str(self.index_path))
        with open(self.metadata_path) as f:
            self.metadata = json.load(f)
        
        print("Vector Store loaded.")
    
    def get_chunk(self, idx):
        return self.metadata[str(idx)]
    
    def search(self, query_text:str, k: int=5):
        """
        Performs a similarity search against the index.
        query_text: The users query string
        returns: A list of top k relevant text chunks(table schemas)
        """
        if self.index is None or self.metadata is None:
            raise RuntimeError("Vector store must be loaded before searching.")
        
        query_embedding = client.embeddings.create(
            model = "text-embedding-3-small",
            input = [query_text]
        ).data[0].embedding

        matrix = np.array([query_embedding]).astype("float32")

        # D: Distances, I: Indices of the nearest neighbors
        D, I = self.index.search(matrix,k)

        results = []
        for index_id in I[0]:
            results.append(self.get_chunk(index_id))
        
        return results
