# from artwork import get_artworks
# from artists import get_artist
from museum.artists import get_artist


def main():
    artist = input("Artist: ")
    artists = get_artist(query=artist, limit=3)
    for artist in artists:
        print(f"* {artist}")

if __name__ == "__main__":
    main()
