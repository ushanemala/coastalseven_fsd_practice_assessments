
import random

print("Number Guessing Game!")

play_again = "yes"

while play_again == "yes":

    number = random.randint(1, 100)
    attempts = 0

    print("\nGuess a number between 1 and 100.")

    while True:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess == number:
            print("You guessed it correctly!")
            print("Number of attempts:", attempts)
            break

        elif guess < number:
            print("Too low!")

        else:
            print("Too high!")

        difference = abs(number - guess)

        if difference <= 5:
            print("Very Hot")
        elif difference <= 15:
            print("Warm")
        else:
            print("Cold")

    play_again = input("\nDo you want to play again? (yes/no): ")
    play_again = play_again.lower()

print("\nThank you for playing.")
