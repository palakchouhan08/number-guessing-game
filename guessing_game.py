import random

number = random.randint(1, 100)
guess = None

print("Welcome to Number Guessing Game")
print("Guess a number between 1 and 100")

while guess != number:
    guess = int(input("Enter your guess: "))

    if guess < number:
        print("Too Low!")
    elif guess > number:
        print("Too High!")
    else:
        print("Congratulations! You guessed the correct number.")
