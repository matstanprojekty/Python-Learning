import requests

def get_artist(query, limit):
    try:
        response = requests.get(
            "https://api.artic.edu/api/v1/agents/search",
            params={"q": query, "limit": limit},
            headers={"AIC-User-Agent": "cs50-practice"},
        )
        content = response.json()  # Parses the JSON API response into a Python dictionary
    except requests.RequestException:
        return []

    return [artist["title"] for artist in content["data"]]
