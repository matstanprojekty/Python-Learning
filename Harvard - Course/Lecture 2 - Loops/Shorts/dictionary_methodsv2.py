WORDS = {"PAIR": 4, "HAIR": 4, "CHAIR": 5, "GRAPHIC": 7}

def main():
    print("Welcome to Spelling Bee!")
    print(f"These were the options for the day before: " )
    for word, points in WORDS.items():
        print(f"{word} was worth {points} points.")
         
    print("Your lettrs are : A, I P C R H G")
    WORDS_DONE = {}

    while len(WORDS) > 0:
        print(f"{len(WORDS)} words left!")
        guess = input("Guess a word: ").upper().strip()

        if guess == "GRAPHIC":
            WORDS.clear()
            print("You have won evertyhing. The game is already over.")
            return
        elif guess in WORDS.keys():
            points = WORDS.pop(guess)
            WORDS_DONE[guess] = points
            print(f"Good Job! You score {points} points!")
        elif guess in WORDS_DONE:
            print(f"The word {guess} was already taken for {WORDS_DONE[guess]} points")
        else:
            print("Try again!")

    # print(f"The game is over. You gained {total_points}.")
    print(f"The game is over. You gained {sum(WORDS_DONE.values())} points")
main()