import json
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent

DATA_PATH = PROJECT_DIR / "data" / "processed" / "dresses_with_id.json"

with open(DATA_PATH, "r", encoding="utf-8") as f:
    dresses = json.load(f)

# Отсекаем пустые записи (где нет ни цены, ни описания)
dresses = [d for d in dresses if d["price"] is not None or d["description"]]


def dress_to_chunk(dress):
    """Converts a wedding dress record into a RAG text chunk."""

    parts = [f"passage: Wedding dress: {dress['name']}"]

    if dress.get("collection"):
        parts.append(f"Collection: {dress['collection']}")

    if dress.get("price") is not None:
        parts.append(f"Price: {dress['price']} RUB")

    if dress.get("description"):
        parts.append(f"Description: {dress['description']}")

    if dress.get("extras"):
        extras = "; ".join(
            f"{e['item']} ({e['price']} RUB)"
            if e.get("price") is not None
            else e["item"]
            for e in dress["extras"]
        )
        parts.append(f"Extras: {extras}")

    return "\n".join(parts)


# Создаём чанки
chunks = []
for d in dresses:
    chunks.append({
        "id": d["id"],
        "text": dress_to_chunk(d),
        "metadata": {
            "name": d["name"],
            "collection": d["collection"],
            "price": d["price"],
            "source_file": d["source_file"],
            "page": d["page"]
        }
    })

print(f"✅ Создано чанков: {len(chunks)}")
