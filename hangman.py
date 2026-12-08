
import random

# List of predefined words
words = ["python", "apple", "college", "computer", "student"]

# Select a random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Maximum incorrect attempts
max_attempts = 6
wrong_guesses = 0

print("================================")
print("       WELCOME TO HANGMAN")
print("================================")

# Main game loop
while wrong_guesses < max_attempts:

    display = ""

    # Display guessed and hidden letters
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nGuess the word:", display)
    print("Attempts remaining:", max_attempts - wrong_guesses)

    # Check whether the player won
    if all(letter in guessed_letters for letter in word):
        print("\nCongratulations! You won!")
        break

    # Get input from player
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet!")
        continue

    # Check repeated guesses
    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    # Check the guessed letter
    if guess in word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        wrong_guesses += 1

# Check losing condition
else:
    print("\nGame Over!")
    print("The correct word was:", word)

print("\nThank you for playing!")