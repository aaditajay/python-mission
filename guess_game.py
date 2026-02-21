import random

print("Number Guessing Game")
while True:
    sno = random.randint(1,100)
    attempts = 0
    max_attempts = 5

    print("\nI have selected a no.")
    print("You have", max_attempts,"attempts")
    while attempts < max_attempts:
        guess = int(input("Enter your guess:"))
        attempts+=1

        if guess<sno:
            print("Too Low")
        elif guess>sno:
            print("Too High")
        else:
            print("Conngratulations! You guessed it")
            break
    if guess!=sno:
        print("Game Over!No.=",sno)
    again=input("Try Again? (Yes/No)")
    if again.lower()!="yes":
        print("Thanks for playing!")
        break