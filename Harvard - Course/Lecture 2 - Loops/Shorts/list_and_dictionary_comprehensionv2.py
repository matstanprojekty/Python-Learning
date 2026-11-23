import string


def get_words(counts, words):
    for word in words:
        # Remove punctuation and convert to lowercase
        clean_word = word.strip(string.punctuation).lower() # this combination of strip and (string.punctuation) removes first all letters from the left and right and then it also takes these included in parethasis
        if clean_word:
            if clean_word in counts:
                counts[clean_word] += 1
            else:
                counts[clean_word] = 1
    return counts


def main():
    counts = {}
    text = "Karol Strasburger is primarily known for his signature dry jokes ( suchary ) on the game show Familiada, alongside candid interviews on faith, fatherhood, and aging. Because he is an actor and television host rather than a politician, he does not have one single famous speech, though several of his recent public remarks have drawn widespread media attention."

    words = text.split() # it splits the text into the list accodring to indicated divider (in this case it is empty so the spacebar is being taken)
    get_words(counts, words)
    print(counts)


main()
