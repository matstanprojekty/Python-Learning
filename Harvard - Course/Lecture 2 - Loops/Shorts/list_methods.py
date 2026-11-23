def main():
    history = []

    while True:
        action = input("Action: ").lower()

        if action == "undo":
            undone = history.pop() # take out the last element from the list
            print(f"Undone {undone}")
        elif action == "restart":
            history.clear() # clear the whole list
        else:
            history.append(action) # append a value inside the list at the last position
        print(history)

main()