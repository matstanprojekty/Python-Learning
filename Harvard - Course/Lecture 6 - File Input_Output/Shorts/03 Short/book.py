def main():
    with open("alice.txt", "r") as file1:
        contents = file1.readlines()

    chapter1 = contents[9:240]
    with open("chapter1.txt", "w") as file2:
        file2.writelines(chapter1)

main()