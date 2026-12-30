
import json
from collections import Counter
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parents[2]

DATA_PATH = PROJECT_DIR / "data" / "processed" / "dresses.json"
with open(DATA_PATH, "r", encoding="utf-8") as file:
    dresses = json.load(file)


print("=" * 50)
print("BRIDALMIND DATA QUALITY REPORT")
print("=" * 50)

# 1. Total records
print(f"\nTotal records: {len(dresses)}")

# 2. Records without prices
missing_prices = [
    dress for dress in dresses
    if dress["price"] is None
]

print(f"\nRecords without prices: {len(missing_prices)}")

for dress in missing_prices:
    print(
        f"- {dress['name']} | "
        f"{dress['collection']} | "
        f"Page {dress['page']}"
    )

# 3. Duplicate names
name_counts = Counter(
    (dress["collection"], dress["name"])
    for dress in dresses
)

duplicates = {
    key: count
    for key, count in name_counts.items()
    if count > 1
}

print(f"\nRepeated names: {len(duplicates)}")

for (collection, name), count in duplicates.items():
    print(f"- {name} ({collection}): {count} records")

# 4. Empty descriptions
empty_descriptions = [
    dress for dress in dresses
    if not dress["description"].strip()
]

print(
    f"\nRecords with empty descriptions: "
    f"{len(empty_descriptions)}"
)

# 5. Extras without prices
extras_without_prices = []

for dress in dresses:
    for extra in dress["extras"]:
        if extra["price"] is None:
            extras_without_prices.append(
                (dress["name"], extra["item"])
            )

print(
    f"\nExtras without prices: "
    f"{len(extras_without_prices)}"
)

for dress_name, item in extras_without_prices:
    print(f"- {dress_name}: {item}")

print("\n" + "=" * 50)
print("DATA QUALITY CHECK COMPLETED")
print("=" * 50)
