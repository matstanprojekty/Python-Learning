import json
import requests
import sys

if len(sys.argv) != 2:
    sys.exit()

resposne = requests.get("https://itunes.apple.com/search?entity=song&limit=10&term=" + sys.argv[1])

object = resposne.json()
for result in object["results"]:
    print(result["trackName"])