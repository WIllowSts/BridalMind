import json
import re
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parents[2]

RAW_TEXT_PATH = PROJECT_DIR / "data" / "interim" / "raw_text.json"
OUTPUT_PATH = PROJECT_DIR / "data" / "processed" / "dresses.json"

with open(RAW_TEXT_PATH, "r", encoding="utf-8") as f:
    raw = json.load(f)

# Все известные названия платьев (собраны из PDF)
KNOWN_NAMES = [
    # Римские каникулы
    "Ното", "Соло Ту", "Анима", "Ругиада", "Пеония", "Липари", "Ми Амор",
    "Чиара", "Лючия", "Лукреция", "Сотто ил Соле", "Симфония",
    "Римские каникулы", "Фонтана", "Фантазия", "Верона", "Тереза",
    "Брезза", "Альба", "Венеция", "Роза", "Лавиния", "Кальяри",
    "Флавия", "Катания", "Саленто", "Инфинито", "Ирис",
    # Делизия
    "Падуя", "Тоскана", "Джиованна", "Турин", "Эмоционе", "Тренто",
    "Арте", "Делизия", "Позитано", "Парма", "Матера", "Даниэла",
    "Равенна", "Доломиты", "Этерна", "Генуя", "Ваниль", "Элеттра",
    "Белладжио", "Апулия", "Равелло", "Исола", "Санремо", "Легенда",
    # Эссенза
    "Парадайз", "Неаполь", "Федельта", "Коста", "Флоренция", "Феникс",
    "Милан", "Юнион", "Джардино", "Сенерита", "Миа Вита", "Карезза",
    "Лагуна", "Дольчезза", "Алессия", "Комо", "Мартина", "Долорез",
    "Баче", "Рим", "Капри", "Илария", "Эссенза"
]

# Сортируем по длине — чтобы "Сотто ил Соле" нашлось раньше "Сотто"
KNOWN_NAMES_SORTED = sorted(KNOWN_NAMES, key=len, reverse=True)




def find_price(text):
    # Prices with thousand separators: 22 500 руб.
    pattern = r"(?<!\d)(\d{1,3}[ \u00A0]\d{3})\s*руб"

    matches = re.findall(pattern, text, re.IGNORECASE)

    if matches:
        value = matches[-1]
        return int(re.sub(r"\s+", "", value))

    # Prices without separators: 22500 руб.
    pattern = r"(?<!\d)(\d{4,6})\s*руб"

    matches = re.findall(pattern, text, re.IGNORECASE)

    if matches:
        return int(matches[-1])

    return None




def parse_page(text, page_num, source_file, collection):
    """Разбивает страницу на блоки по названиям платьев."""
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    dresses = []
    current = None

    for i, line in enumerate(lines):
        # Проверяем, начинается ли строка с известного названия
        found_name = None
        for name in KNOWN_NAMES_SORTED:
            if line.startswith(name):
                found_name = name
                break

        if found_name:
            # Сохраняем предыдущее платье
            if current:
                dresses.append(current)
            # Начинаем новое
            current = {
                "name": found_name,
                "collection": collection,
                "source_file": source_file,
                "page": page_num,
                "price": None,
                "description": "",
                "extras": []
            }
            # Если в этой же строке есть цена (например, "Тоскана 20 300 руб.")
            price = find_price(line)
            if price:
                current["price"] = price

        elif current:
            # Это строка внутри блока платья
            price = find_price(line)

            # Если строка начинается с ключевого слова доплаты
            if re.match(r"^(без|с|со|болеро|баска|юбка|корсет|рукава|шлейф|тюрнюр|бретел)", line.lower()):
                if price:
                    current["extras"].append({"item": line, "price": price})
                else:
                    current["extras"].append({"item": line, "price": None})
            elif price and not current["price"]:
                current["price"] = price
            else:
                # Это описание
                if line and not re.match(r"^\d+$", line):  # игнорируем номера страниц
                    current["description"] += " " + line

    if current:
        dresses.append(current)

    return dresses


# Прогоняем по всем файлам
all_dresses = []

# Соответствие файл → коллекция
COLLECTIONS = {
    "2027_АК_price_list_Rimskie_kanikuli.pdf": "Римские каникулы",
    "2027 АК prise_list Delizia.pdf": "Делизия",
    "2027 DR price_list Essenza.pdf": "Эссенза"
}

for filename, pages in raw.items():
    collection = COLLECTIONS.get(filename, "Неизвестно")
    for p in pages:
        parsed = parse_page(p["text"], p["page"], filename, collection)
        all_dresses.extend(parsed)

all_dresses = [
    d for d in all_dresses
    if not (
        d["name"] == d["collection"]
        and d["price"] is None
        and not d["description"]
        and not d["extras"]
    )
]
# Очищаем description: убираем лишние пробелы
for d in all_dresses:
    d["description"] = d["description"].strip()

with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump(all_dresses, f, ensure_ascii=False, indent=4)

print(f"✅ Найдено платьев: {len(all_dresses)}")
print(f"✅ Сохранено в dresses.json")

test_cases = [
    "Элеттра 95 22 500 руб.",
    "Падуя 13 200 руб.",
    "Тоскана 20300 руб.",
    "Болеро 3 200 руб.",
    "Описание без цены"
]

for text in test_cases:
    print(text, "->", find_price(text))