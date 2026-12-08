import requests

def get_artworks(query, limit):
    try:
        response = requests.get(
            "https://api.artic.edu/api/v1/artworks/search",
            params={"q": query, "limit": limit},
            headers={"AIC-User-Agent": "cs50-practice"},
        )
        content = response.json()  # Parses the JSON API response into a Python dictionary
    except requests.RequestException:
        return []

    return [artwork["title"] for artwork in content["data"]]
