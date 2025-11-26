import random


def play_game():
    secret_number = random.randint(1, 10)
    attempts = 0

    print("\n Welcome to the Number Guessing Game!")
    print("I have selected a number between 1 and 10.")
    print("""Please enter a valid number""", secret_number)

    while True:
        try:
            guess = int(input("\n Enter your guess: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low. Try again. ", secret_number)
        elif guess > secret_number:
            print("Too high. Try again.", secret_number)
        else:
            print(f"\nCongratulations! You guessed the number in {attempts} attempts!")
            break

    print("\n Do you want to play again? (yes/no)")
    if input().lower() == "yes":
        play_game()


play_game()
