def main():
    difficulty = input("Difficult or Casual? ")
    if not (difficulty == "Difficult" or difficulty == "Casual"):
        print("Enter a valid diffculty level.")
        return

    players = input("Multiplayer or Single-player? ")
    if not (players == "Multiplayer" or players == "Single-player"):
        print("Enter a valid number of players.")
        return   

    if difficulty == "Difficult" and players=="Multiplayer":
        recommend("Poker")
    elif difficulty=="Diffcult" and players=="Single-player":
        recommend("Krylion")
    elif difficulty=="Causal" and players=="Multiplayer":
        recommend("Hearts")
    else:
        recommend("Clock")

def recommend(game):
    print("You might like:", game)

main()