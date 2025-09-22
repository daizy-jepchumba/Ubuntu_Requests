import requests
import os
from urllib.parse import urlparse
import hashlib

def fetch_image(url):
    """
    Downloads an image from the given URL and saves it in Fetched_Images directory.
    Returns the filepath if successful, or None if failed.
    """

    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch the image
        headers = {"User-Agent": "UbuntuFetcher/1.0"}  # respectful header
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # raise error for bad HTTP codes

        # Check if the response is actually an image
        content_type = response.headers.get("Content-Type", "")
        if "image" not in content_type:
            print(f"✗ Skipped: {url} (not an image, got {content_type})")
            return None

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  # fallback if no filename
            filename = "downloaded_image.jpg"

        # Prevent duplicates using hash of content
        file_hash = hashlib.md5(response.content).hexdigest()
        filename = f"{file_hash}_{filename}"

        filepath = os.path.join("Fetched_Images", filename)

        if os.path.exists(filepath):
            print(f"⚠ Duplicate skipped: {filename}")
            return None

        # Save the image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        return filepath

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred for {url}: {e}")

    return None


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Accept multiple URLs at once, separated by spaces
    urls = input("Please enter one or more image URLs (separated by spaces): ").split()

    if not urls:
        print("No URLs provided. Exiting.")
        return

    for url in urls:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
