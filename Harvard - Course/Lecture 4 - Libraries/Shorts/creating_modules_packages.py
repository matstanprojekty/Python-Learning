import json
import requests

def main():
    artist = input("Artist: ")
    artworks = get_artworks(query=artist, limit=3)
    for artwork in artworks:
        print(f"* {artwork}")

def get_artworks(query, limit):
    try:
        response = requests.get(
            "https://api.artic.edu/api/v1/artworks/search",
            params={"q": query, "limit": limit},
            headers={"AIC-User-Agent": "cs50-practice"},
        )
        response.raise_for_status()
        content = response.json()  # Parses the JSON API response into a Python dictionary
    except requests.RequestException:
        return []

    print(json.dumps(content, indent=2))  # Formats the dictionary back into indented JSON to display it

    return [artwork["title"] for artwork in content["data"]]

if __name__ == "__main__":
    main()
