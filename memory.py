
# pyright: reportMissingImports=false
# ---------- memory.py ----------
import os
import faiss
import pickle
from sentence_transformers import SentenceTransformer  # type: ignore[reportMissingImports]

def ensure_dir(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)

class FaissMemory:
    """
    Persistent memory layer using FAISS for vector search and SentenceTransformers for embeddings.
    Stores an index on disk plus a metadata store mapping vector IDs to text & metadata.
    """
    def __init__(self,
                 index_path: str = "./memory/faiss_index.idx",
                 meta_path: str = "./memory/faiss_meta.pkl",
                 model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        self.index_path = index_path
        self.meta_path = meta_path
        self.model = SentenceTransformer(model_name)
        self.dim = self.model.get_sentence_embedding_dimension()

        # Load or create FAISS index
        if os.path.exists(self.index_path) and os.path.exists(self.meta_path):
            self.index = faiss.read_index(self.index_path)
            with open(self.meta_path, 'rb') as f:
                self.metadata = pickle.load(f)
            # next vector id is len(metadata)
            self.next_id = len(self.metadata)
        else:
            ensure_dir(self.index_path)
            ensure_dir(self.meta_path)
            # Flat L2 index; for production consider HNSW or IVF
            self.index = faiss.IndexFlatL2(self.dim)
            self.metadata = {}  # mapping id -> {'text': str, 'meta': dict}
            self.next_id = 0

    def add(self, text: str, meta: dict = None):
        """
        Embed & add a new text snippet to the index. Persist index + metadata.
        """
        vector = self.model.encode([text])
        # assign id and add
        vid = self.next_id
        self.index.add(vector)
        self.metadata[vid] = { 'text': text, 'meta': meta or {} }
        self.next_id += 1
        # persist
        faiss.write_index(self.index, self.index_path)
        with open(self.meta_path, 'wb') as f:
            pickle.dump(self.metadata, f)


    def retrieve(self, query: str, top_k: int = 5):
        """
        Embed query and return top_k memory entries as list of dicts with 'text' and 'meta'.
        """
        qv = self.model.encode([query])
        D, I = self.index.search(qv, top_k)
        results = []
        for idx in I[0]:
            if idx < 0:
                continue
            entry = self.metadata.get(int(idx))
            if entry:
                results.append(entry)
        return results


# Default persistent memory store instance
memory_store = FaissMemory(
    index_path="memory/faiss.index",
    meta_path="memory/faiss_metadata.pkl",
    model_name="sentence-transformers/all-MiniLM-L6-v2",
)

