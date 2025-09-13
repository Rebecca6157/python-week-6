"""
Ubuntu-Inspired Image Fetcher
-----------------------------
"I am because we are"

This program fetches an image from the internet, saves it into a folder,
and handles errors respectfully. It reflects Ubuntu principles:
- Community: Connects to the wider web to fetch shared images
- Respect: Handles errors gracefully
- Sharing: Organizes images into a folder for later use
- Practicality: Creates a useful image-fetching tool
"""

import os
import requests
from urllib.parse import urlparse

# Ask the user for an image URL
url = input("🌍 Enter the image URL: ").strip()

# Create the "Fetched_Images" directory if it doesn’t exist
save_dir = "Fetched_Images"
os.makedirs(save_dir, exist_ok=True)

try:
    # Extract filename from the URL
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)

    # If no filename in URL, generate one
    if not filename:
        filename = "downloaded_image.jpg"

    file_path = os.path.join(save_dir, filename)

    # Fetch the image
    response = requests.get(url, stream=True)
    response.raise_for_status()  # Raise HTTPError for bad responses

    # Save the image in binary mode
    with open(file_path, "wb") as f:
        for chunk in response.iter_content(1024):
            f.write(chunk)

    print(f"✅ Image successfully saved as: {file_path}")

except requests.exceptions.MissingSchema:
    print("⚠️ Invalid URL. Make sure it starts with http:// or https://")
except requests.exceptions.ConnectionError:
    print("⚠️ Connection error. Please check your internet connection.")
except requests.exceptions.HTTPError as e:
    print(f"⚠️ HTTP error: {e}")
except Exception as e:
    print(f"⚠️ Unexpected error: {e}")
