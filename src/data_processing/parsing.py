
import pdfplumber
import json
from pathlib import Path


# Project paths
PROJECT_DIR = Path(__file__).resolve().parents[2]

RAW_DIR = PROJECT_DIR / "data" / "raw"
OUTPUT_PATH = PROJECT_DIR / "data" / "interim" / "raw_text.json"


def extract_text_from_pdf(path):
    pages = []

    with pdfplumber.open(path) as pdf:
        for i, page in enumerate(pdf.pages):
            text = page.extract_text() or ""

            pages.append({
                "page": i + 1,
                "text": text
            })

    return pages


# PDF catalogues
files = [
    "2027_АК_price_list_Rimskie_kanikuli.pdf",
    "2027 АК prise_list Delizia.pdf",
    "2027 DR price_list Essenza.pdf"
]


all_pages = {}

for filename in files:
    pdf_path = RAW_DIR / filename

    all_pages[filename] = extract_text_from_pdf(pdf_path)

    print(f"{filename}: {len(all_pages[filename])} pages")


# Save extracted text
with open(OUTPUT_PATH, "w", encoding="utf-8") as fp:
    json.dump(all_pages, fp, ensure_ascii=False, indent=2)

print("Saved raw_text.json successfully!")
