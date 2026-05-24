import json
import requests

ZIP_API_URL = "https://api.zippopotam.us/us/{zip_code}"

def fetch_zip_profile(zip_code):
    url = ZIP_API_URL.format(zip_code=str(zip_code).zfill(5))

    response = requests.get(url, timeout=10)

    if response.status_code == 404:
        raise ValueError(f"No ZIP profile found for {zip_code}")

    response.raise_for_status()
    data = response.json()

    place = data["places"][0]

    return {
        "zip": data.get("post code"),
        "city": place.get("place name"),
        "state": place.get("state"),
        "state_abbreviation": place.get("state abbreviation"),
        "country": data.get("country"),
        "latitude": place.get("latitude"),
        "longitude": place.get("longitude"),
    }

def main():
    sample_zip = "92101"
    profile = fetch_zip_profile(sample_zip)

    print("API call passed.")
    print(f"Retrieved location profile for ZIP {sample_zip}:")
    print(json.dumps(profile, indent=2))

if __name__ == "__main__":
    main()
