import requests
import json
import os

# Путь к папке data (на уровень выше scripts)
DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')
os.makedirs(DATA_DIR, exist_ok=True)


def download_geojson():
    print(" Скачиваем GeoJSON Москвы (округа)...")

    # Ссылка на GeoJSON (официальный портал открытых данных или GitHub)
    url = "https://raw.githubusercontent.com/codeforgermany/click_that_hood/main/public/data/moscow.geojson"

    try:
        response = requests.get(url)
        if response.status_code == 200:
            filepath = os.path.join(DATA_DIR, 'moscow_districts.geojson')
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(response.json(), f, ensure_ascii=False, indent=2)
            print(f"✅ Успешно сохранено в: {filepath}")
        else:
            print(f"❌ Ошибка скачивания: {response.status_code}")
    except Exception as e:
        print(f"❌ Ошибка: {e}")


if __name__ == "__main__":
    download_geojson()