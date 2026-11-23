WORDS = {"PAIR": 4, "HAIR": 4, "CHAIR": 5}

def main():
    print("Welcome to Spelling Bee!")
    print("Your lettrs ae :A, I P C R H G")
    WORDS_DONE = {}
    total_points = 0

    while len(WORDS) > 0:
        print(f"{len(WORDS)} words left!")
        guess = input("Guess a word: ").upper().strip()

        if guess in WORDS.keys():
            points = WORDS.pop(guess)
            total_points += points
            WORDS_DONE[guess] = points
            print(f"Good Job! You score {points} points!")
        elif guess in WORDS_DONE:
            print(f"The word {guess} was already taken for {WORDS_DONE[guess]} points")
        else:
            print("Try again!")

    # print(f"The game is over. You gained {total_points}.")
    print(f"The game is over. You gained {sum(WORDS_DONE.values())} points")
main()