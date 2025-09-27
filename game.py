# Simple Number Guessing Game

import random

def main():
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 20.")

    # Pick a random number
    secret = random.randint(1, 20)

    tries = 0
    guess = None

    # Loop until correct guess
    while guess != secret:
        try:
            guess = int(input("Take a guess: "))
            tries += 1
            if guess < secret:
                print("Too low, try again.")
            elif guess > secret:
                print("Too high, try again.")
            else:
                print(f"Good job! You guessed it in {tries} tries.")
        except ValueError:
            print("Please enter a valid number.")

if __name__ == "__main__":
    main()
