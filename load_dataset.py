import os
import requests

FUSEKI_DATA_URL = "http://localhost:3030/recipes/data"
TTL_FILE = "recipes_partial.ttl"
FUSEKI_USER = os.getenv("FUSEKI_USER", "admin")
FUSEKI_PASSWORD = os.getenv("FUSEKI_PASSWORD", "admin")

def main():
    print(f"Uploading {TTL_FILE} to Fuseki...")
    
    # فتح الملف بنمط ثنائي (Binary Mode) وعمل الـ POST المطلوبة بالتحدي
    with open(TTL_FILE, "rb") as f:
        headers = {"Content-Type": "text/turtle"}
        response = requests.post(
            FUSEKI_DATA_URL,
            data=f,
            headers=headers,
            auth=(FUSEKI_USER, FUSEKI_PASSWORD)
        )
    
    # التحقق من نجاح عملية الرفع (2xx) وإطلاق استثناء في حال الفشل
    response.raise_for_status()
    print("Dataset loaded successfully into Fuseki!")

if __name__ == "__main__":
    main()