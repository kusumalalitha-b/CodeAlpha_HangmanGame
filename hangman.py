import random

# 5 predefined words
words = ["python", "apple", "school", "guitar", "planet"]

# Pick one word at random
secret_word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_wrong = 6

print("Welcome to Hangman!")

# Keep playing while the player has chances left
while wrong_guesses < max_wrong:
    # Show guessed letters, and "_" for the rest
    display = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display += letter
        else:
            display += "_"

    print("\nWord:", " ".join(display))
    print("Guessed so far:", ", ".join(guessed_letters))
    print("Chances left:", max_wrong - wrong_guesses)

    # All letters found
    if display == secret_word:
        print("\nYou win! The word was:", secret_word)
        break

    guess = input("Guess a letter: ").strip().lower()

    # Invalid or repeated input doesn't cost a chance
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
    elif guess in guessed_letters:
        print("You already guessed that letter.")
    else:
        guessed_letters.append(guess)
        if guess in secret_word:
            print("Correct!")
        else:
            wrong_guesses += 1
            print("Wrong!")
else:
    # Runs only if the loop ends without "break"
    print("\nGame over! The word was:", secret_word)
