import time

for i in range(5, 0, -1):
    # Because there is no newline character, this text might 
    # sit invisibly in the buffer for 5 seconds and burst out all at once.
    print(i, end=' ', flush=True)  # Setting flush=True forces each number onto the screen 
    # exactly when the code executes.
    time.sleep(1)

print("Blast off!")
