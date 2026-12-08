import csv
from pathlib import Path
from shutil import copy2

ROOT = Path(__file__).resolve().parent
CSV_PATH = ROOT / "NewAcne_ru_200726-210926_log.csv"
SKIN_DIR = ROOT / "skin"
OUT_DIR = ROOT / "out"


def main():
    OUT_DIR.mkdir(exist_ok=True)

    # Читаем названия фотографий из первой колонки CSV
    with CSV_PATH.open("r", encoding="utf-8-sig", newline="") as f:
        csv_names = {row[0].strip() for row in csv.reader(f) if row}

    matched = 0
    unmatched = 0

    # Перебираем фотографии
    for photo in sorted(SKIN_DIR.glob("*.jpeg")):
        if photo.name in csv_names:
            print(f"Matched: {photo.name}")
            matched += 1
        else:
            copy2(photo, OUT_DIR / photo.name)
            unmatched += 1

    # Итоговая статистика
    print("\n--- Statistics ---")
    print(f"Unique photo names in CSV: {len(csv_names)}")
    print(f"Total photos in skin: {matched + unmatched}")
    print(f"Matched photos: {matched}")
    print(f"Unmatched photos: {unmatched}")
    print(f"Copied to out: {unmatched}")


if __name__ == "__main__":
    main()