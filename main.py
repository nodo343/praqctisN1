import json
import time
from concurrent.futures import ThreadPoolExecutor

import requests


BASE_URL = "http://jsonplaceholder.typicode.com/photos"
PHOTO_COUNT = 5000
MAX_WORKERS = 20
RETRY_COUNT = 3


def fetch_photo(photo_id):
    for attempt in range(RETRY_COUNT):
        try:
            response = requests.get(f"{BASE_URL}/{photo_id}", timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.RequestException:
            if attempt == RETRY_COUNT - 1:
                raise
            time.sleep(0.5)


def main():
    start_time = time.time()
    photos = []

    print("Fetching photos...")

    photo_ids = range(1, PHOTO_COUNT + 1)
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        for index, photo in enumerate(executor.map(fetch_photo, photo_ids), start=1):
            photos.append(photo)
            if index % 500 == 0:
                print(f"Fetched {index} photos...")

    with open("photos.json", "w", encoding="utf-8") as file:
        json.dump(photos, file, ensure_ascii=False, indent=4)

    end_time = time.time()
    print("photos.json file has been created.")
    print(f"Total execution time: {end_time - start_time:.2f} seconds")


if __name__ == "__main__":
    main()
