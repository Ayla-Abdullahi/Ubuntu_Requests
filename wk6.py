import os
import requests
import hashlib
from urllib.parse import urlparse

def fetch_images():
    print(" Welcome to Ubuntu Image Fetcher by Ayla.")
    print("A tool for mindfully collecting images from the web")
    print(" You can enter multiple image URLs separated by spaces.")
    print("Enter image URLs (separated by spaces):")
    urls = input(">>> ").strip().split()

    # Directory for storing images
    folder_name = "Fetched_Images"
    os.makedirs(folder_name, exist_ok=True)

    # Track downloaded files (hashes to avoid duplicates)
    downloaded_hashes = set()

    for url in urls:
        try:
            # Respect: fetch image with timeout
            response = requests.get(url, stream=True, timeout=10)
            response.raise_for_status()

            # Check important headers
            content_type = response.headers.get("Content-Type", "")
            if "image" not in content_type.lower():
                print(f"⚠️ Skipped: {url} (Not an image, content-type={content_type})")
                continue

            # Compute hash to prevent duplicates
            file_bytes = b""
            for chunk in response.iter_content(chunk_size=8192):
                file_bytes += chunk
            file_hash = hashlib.md5(file_bytes).hexdigest()

            if file_hash in downloaded_hashes:
                print(f"♻️ Skipped duplicate: {url}")
                continue

            downloaded_hashes.add(file_hash)

            # Extract filename from URL or create one
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)
            if not filename:
                filename = f"fetched_image_{len(downloaded_hashes)}.jpg"

            file_path = os.path.join(folder_name, filename)

            # Save file in binary mode
            with open(file_path, "wb") as file:
                file.write(file_bytes)

            print(f"✅ Image saved: {file_path}")

        except requests.exceptions.RequestException as e:
            print(f"⚠️ Respectfully handled error for {url}: {e}check on the below reason.")

if __name__ == "__main__":
    fetch_images()
