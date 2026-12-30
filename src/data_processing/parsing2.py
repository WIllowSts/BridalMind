import json
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_DIR / "data" / "processed"

INPUT_PATH = DATA_DIR / "dresses.json"
OUTPUT_PATH = DATA_DIR / "dresses_with_id.json"

with open(INPUT_PATH, "r", encoding="utf-8") as f:
    dresses = json.load(f)

def make_id(dress):
    """Генерирует id из коллекции и названия."""
    collection = dress["collection"].lower()
    name = dress["name"].lower()
    # Транслитерация русских букв
    translit = {
        "а": "a", "б": "b", "в": "v", "г": "g", "д": "d",
        "е": "e", "ё": "e", "ж": "zh", "з": "z", "и": "i",
        "й": "y", "к": "k", "л": "l", "м": "m", "н": "n",
        "о": "o", "п": "p", "р": "r", "с": "s", "т": "t",
        "у": "u", "ф": "f", "х": "h", "ц": "ts", "ч": "ch",
        "ш": "sh", "щ": "sch", "ъ": "", "ы": "y", "ь": "",
        "э": "e", "ю": "yu", "я": "ya", " ": "_", "-": "_"
    }
    def tr(s):
        return "".join(translit.get(c, c) for c in s)

    return f"{tr(collection)}_{tr(name)}"

for d in dresses:
    d["id"] = make_id(d)

with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump(dresses, f, ensure_ascii=False, indent=4)
print(f"✅ Добавлено id для {len(dresses)} платьев")