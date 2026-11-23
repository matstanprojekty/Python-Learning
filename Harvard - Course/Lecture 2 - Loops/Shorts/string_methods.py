SHOWS = [
    " Avatar: the last airbender",
    "Ben 10",
    "Arthur",
    " Spongebob Squarepants",
    "Phineas and ferb",
    "Kim possible",
    "Jimmy Neutron ",
    "the Proud family"
]

def main():
    cleaned_shows = []
    for show in SHOWS:
        # print(show.capitalize())
        # print(show.title())
        cleaned_shows.append(show.strip().title()) # from left to right without any parenthasis (these have priviledge)
    print(", ".join(cleaned_shows))
main()