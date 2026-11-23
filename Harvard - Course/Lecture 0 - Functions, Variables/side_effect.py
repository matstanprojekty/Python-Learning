emotion = "v.v"

def main():
    global emotion
    say("Hi, is anyone ther?")
    emotion = ":D"
    say("Oh, hi!")

def say(phrase):
    print(phrase + " " + emotion)

main()