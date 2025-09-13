import requests
import os
import hashlib
from urllib.parse import urlparse

def fetch_image(url, saved_hashes):
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch the image with respectful timeout
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise for HTTP errors

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:
            filename = "downloaded_image.jpg"

        filepath = os.path.join("Fetched_Images", filename)

        # Check for duplicates using hash
        file_hash = hashlib.md5(response.content).hexdigest()
        if file_hash in saved_hashes:
            print(f"⚠ Duplicate detected, skipping: {filename}")
            return

        # Save the image
        with open(filepath, 'wb') as f:
            f.write(response.content)

        # Remember hash
        saved_hashes.add(file_hash)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Ask for multiple URLs
    urls = input("Please enter one or more image URLs (comma separated): ").split(",")

    # Keep track of image hashes to prevent duplicates
    saved_hashes = set()

    for url in [u.strip() for u in urls if u.strip()]:
        fetch_image(url, saved_hashes)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
