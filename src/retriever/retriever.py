from sentence_transformers import SentenceTransformer
import numpy as np

client = SentenceTransformer('all-MiniLM-L6-v2')

class Retriever:
    def __init__(self, vectorstore):
        """
        vectorstore: instance of VectorStore with loaded data and metadata
        """
        self.vs = vectorstore
    
    def embed_query(self, query):
        query_embedding = client.encode(
            [query],
            convert_to_numpy = True,
            normalize_embeddings = True
        )
        return query_embedding.astype("float32")
    
    def search(self, query, top_k = 3):
        """
        Returns top K relevant chunks for the query
        """
        query_embedding = self.embed_query(query)

        distance, indices = self.vs.index.search(query_embedding, top_k)

        results = []
        for idx in indices[0]:
            chunk = self.vs.get_chunk(idx)
            results.append(chunk)
        
        return results
