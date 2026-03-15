guess = input("Guess a letter: ")
guess = guess.lower()
if len(guess) > 1 and not guess.isalpha():
    print("E3")
elif len(guess) > 1:
    print("E1")
elif not guess.isalpha():
    print("E2")
elif len(guess) == 0:
        print("No input!")
elif len(guess) == 1 and guess.isalpha():
    print(guess.lower())