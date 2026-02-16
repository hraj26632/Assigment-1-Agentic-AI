import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
import pickle

class VectorStore:
    def __init__(self, index_path="data/faiss_index"):
        self.index_path = index_path
        self.encoder = SentenceTransformer('all-MiniLM-L6-v2')
        self.dimension = 384  # Dimension for all-MiniLM-L6-v2
        self.index = None
        self.chunks = []
        
        # Load existing index if available
        if os.path.exists(self.index_path + ".index") and os.path.exists(self.index_path + ".pkl"):
            self.load_index()
        else:
            self.index = faiss.IndexFlatL2(self.dimension)

    def add_documents(self, chunks):
        """
        Encodes chunks and adds them to the FAISS index.
        """
        if not chunks:
            return
            
        embeddings = self.encoder.encode(chunks)
        self.index.add(np.array(embeddings).astype('float32'))
        self.chunks.extend(chunks)
        self.save_index()
        print(f"Added {len(chunks)} chunks to valid index.")

    def search(self, query, k=3):
        """
        Searches for the top-k most similar chunks.
        """
        if self.index.ntotal == 0:
            return [], []
            
        query_vector = self.encoder.encode([query])
        distances, indices = self.index.search(np.array(query_vector).astype('float32'), k)
        
        results = []
        scores = []
        for i, idx in enumerate(indices[0]):
            if idx < len(self.chunks):
                results.append(self.chunks[idx])
                scores.append(float(distances[0][i]))
                
        return results, scores

    def save_index(self):
        faiss.write_index(self.index, self.index_path + ".index")
        with open(self.index_path + ".pkl", "wb") as f:
            pickle.dump(self.chunks, f)

    def load_index(self):
        self.index = faiss.read_index(self.index_path + ".index")
        with open(self.index_path + ".pkl", "rb") as f:
            self.chunks = pickle.load(f)
