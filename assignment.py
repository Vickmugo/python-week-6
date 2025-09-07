import os
import requests
from urllib.parse import urlparse
import sys

def fetch_image():
    # Ask user for image URL
    url = input("Enter the image URL: ").strip()

    try:
        # Send GET request
        response = requests.get(url, stream=True, timeout=10)
        response.raise_for_status()  # Raise error if status code is not 200

        # Create directory if it doesn’t exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:  # If no filename in URL
            filename = "downloaded_image.jpg"

        filepath = os.path.join("Fetched_Images", filename)

        # Save image in binary mode
        with open(filepath, "wb") as file:
            for chunk in response.iter_content(1024):
                file.write(chunk)

        print(f"✅ Image successfully saved as: {filepath}")

    except requests.exceptions.MissingSchema:
        print("❌ Invalid URL. Please include 'http://' or 'https://'.")
    except requests.exceptions.ConnectionError:
        print("❌ Connection error. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print("❌ The request timed out. Try again later.")
    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
    except Exception as err:
        print(f"❌ An unexpected error occurred: {err}")
        sys.exit(1)

if __name__ == "__main__":
    fetch_image()
