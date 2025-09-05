import requests
import os
from urllib.parse import urlparse
import hashlib

def fetch_image(url, downloaded_hashes):
    try:
        # Fetch the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Check HTTP status codes

        # --- Challenge: Check headers before saving ---
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipping: {url} (Not an image, content type: {content_type})")
            return

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  # If no filename in URL
            filename = "downloaded_image.jpg"

        # --- Challenge: Prevent duplicates using file hash ---
        file_hash = hashlib.md5(response.content).hexdigest()
        if file_hash in downloaded_hashes:
            print(f"⚠ Duplicate detected. Skipping {filename}")
            return
        downloaded_hashes.add(file_hash)

        # Save the image
        filepath = os.path.join("Fetched_Images", filename)
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Create directory if it doesn't exist
    os.makedirs("Fetched_Images", exist_ok=True)

    # --- Challenge: Multiple URLs ---
    urls = input("Enter one or more image URLs (separated by spaces): ").split()

    downloaded_hashes = set()  # Track duplicates with hashes

    for url in urls:
        fetch_image(url, downloaded_hashes)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
