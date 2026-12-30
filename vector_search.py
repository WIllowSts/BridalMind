import os
import re
import pickle
from pathlib import Path
import faiss
from dotenv import load_dotenv
from unidecode import unidecode
from sentence_transformers import SentenceTransformer
from groq import Groq
from mem0 import MemoryClient

PROJECT_DIR = Path(__file__).resolve().parent

load_dotenv(PROJECT_DIR / ".env")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MEM0_API_KEY = os.getenv("MEM0_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env")

if not MEM0_API_KEY:
    raise ValueError("MEM0_API_KEY not found in .env")


mem_client = MemoryClient(api_key=MEM0_API_KEY)
client = Groq(api_key=GROQ_API_KEY)

model = SentenceTransformer("intfloat/multilingual-e5-small")

MODELS_DIR = PROJECT_DIR / "models"

index_path = MODELS_DIR / "dress_index.faiss"
chunks_path = MODELS_DIR / "chunks.pkl"

if not index_path.exists():
    raise FileNotFoundError("FAISS index not found. Run build_index.py first.")

if not chunks_path.exists():
    raise FileNotFoundError("chunks.pkl not found. Run build_index.py first.")

index = faiss.read_index(str(index_path))

with open(chunks_path, "rb") as file:
    chunks = pickle.load(file)

if index.ntotal != len(chunks):
    raise ValueError("FAISS index and chunks have different sizes.")

print(f"Loaded FAISS index: {index.ntotal} vectors")

if not index_path.exists():
    raise FileNotFoundError(
        "FAISS index not found. Run build_index.py first."
    )

if not chunks_path.exists():
    raise FileNotFoundError(
        "chunks.pkl not found. Run build_index.py first."
    )

index = faiss.read_index(str(index_path))

with open(chunks_path, "rb") as file:
    chunks = pickle.load(file)

if index.ntotal != len(chunks):
    raise ValueError(
        "FAISS index and chunks have different sizes."
    )

print(f"Loaded FAISS index: {index.ntotal} vectors")


def normalize_text(text):
    text = unidecode(text.lower())
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return " ".join(text.split())

def search(query, k=15):

    query_vec = model.encode(
        [f"query: {query}"],
        normalize_embeddings=True
    )

    k = min(k, index.ntotal)

    distances, indices = index.search(
        query_vec.astype("float32"),
        k
    )

    results = []

    query_normalized = normalize_text(query)
    query_words = set(query_normalized.split())

    for dist, idx in zip(distances[0], indices[0]):

        if idx == -1:
            continue

        chunk = chunks[idx]

        name = normalize_text(chunk["metadata"]["name"])
        dress_id = normalize_text(chunk["id"])

        score = float(dist)

        name_match = name in query_words

        id_match = any(
            token in query_words
            for token in dress_id.split()
            if len(token) >= 5
        )

        if name_match or id_match:
            score += 0.5

        results.append({
            "score": score,
            "text": chunk["text"],
            "metadata": chunk["metadata"]
        })

    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return results


def ask(question, user_id="student_user", k=7):

    memory_context = ""

    try:
        memories = mem_client.search(
            question,
            filters={"user_id": user_id}
        )

        if memories and memories.get("results"):
            memory_context = "\n".join(
                m["memory"]
                for m in memories["results"]
            )

    except Exception as e:
        print(f"Memory search skipped: {e}")

    results = search(question, k=k)

    context = "\n\n".join(
        result["text"]
        for result in results
    )


    prompt = f"""You are BridalMind, an AI assistant for a wedding dress salon.

Your task is to answer customers' questions about wedding dresses.

User context:
{memory_context}

Available dress information:
{context}

Rules:
1. Answer using ONLY the available dress information.
2. Never invent prices, descriptions, collections, or accessories.
3. If the requested information is missing, clearly say that you don't have this information.
4. When discussing a specific dress, mention its name and price if available.
5. If several dresses match the request, compare them briefly.
6. Answer in the same language as the user's question.
7. Be friendly, clear, and concise.

Customer question: {question}

Answer:"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.5
    )

    answer = response.choices[0].message.content

    try:
        mem_client.add(
            messages=[
                {"role": "user", "content": question},
                {"role": "assistant", "content": answer}
            ],
            user_id=user_id
        )

    except Exception as e:
        print(f"Memory saving skipped: {e}")

    return {
        "answer": answer,
        "sources": [
            result["metadata"]
            for result in results
        ]
    }



if __name__ == "__main__":

    result = ask(
        "Какие платья имеют корсетную основу?"
    )

    print("\n--- BridalMind Answer ---")
    print(result["answer"])

    print("\n--- Sources ---")

    for source in result["sources"]:
        print(
            source["name"],
            "| Collection:", source["collection"],
            "| Price:", source["price"],
            "| Page:", source["page"]
        )
