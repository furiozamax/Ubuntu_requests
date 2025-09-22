import os
import requests
from urllib.parse import urlparse

image = input("Enter the image URL: ")
print("The image you entered is:", image)
os.makedirs("Fletcher1 images", exist_ok=True)

parsed_url = urlparse(image)
if not all([parsed_url.scheme in ("http", "https"), parsed_url.netloc]):
    print("Invalid URL. Please enter a valid URL starting with http:// or https://")
else:
    try:
        response = requests.get(image, timeout=10)
        response.raise_for_status()
        print("✅ Image downloaded successfully")
    except requests.exceptions.RequestException as e:
        print("❌ Failed to download:", e)







      
