import faiss
import pickle
from pathlib import Path

from sentence_transformers import SentenceTransformer
from rag import chunks

model = SentenceTransformer("intfloat/multilingual-e5-small")

texts = [chunk["text"] for chunk in chunks]

embeddings = model.encode(
    texts,
    show_progress_bar=True,
    normalize_embeddings=True
)


dimension = embeddings.shape[1]

index = faiss.IndexFlatIP(dimension)
index.add(embeddings.astype("float32"))


PROJECT_DIR = Path(__file__).resolve().parent
MODELS_DIR = PROJECT_DIR / "models"

MODELS_DIR.mkdir(exist_ok=True)

faiss.write_index(
    index,
    str(MODELS_DIR / "dress_index.faiss")
)

with open(MODELS_DIR / "chunks.pkl", "wb") as f:
    pickle.dump(chunks, f)

print(f"Index successfully built: {index.ntotal} vectors")
