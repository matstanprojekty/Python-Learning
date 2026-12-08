import requests

def main():
  headers = {"AIC-User-Agent": "cs50-practice"}
  response = requests.get(
      "https://api.artic.edu/api/v1/artworks/search", headers=headers
  )

  print(response.status_code)
  content = response.json()
  for artwork in content["data"]:
    print(f"* {artwork['title']}")


main()
