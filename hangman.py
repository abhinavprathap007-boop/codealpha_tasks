import random


def play_hangman():
    # 5 Predefined words
    words = ["python", "hangman", "developer", "coding", "program"]

    # Select a random word from the list
    secret_word = random.choice(words)

    guessed_letters = set()
    incorrect_guesses = 0
    max_incorrect = 6

    print("========================================")
    print("       Welcome to Hangman Game!         ")
    print("========================================")
    print(f"Guess the word letter by letter.")
    print(f"You have {max_incorrect} incorrect guesses allowed.\n")

    while incorrect_guesses < max_incorrect:
        # Display current word progress with underscores for hidden letters
        displayed_word = [
            letter if letter in guessed_letters else "_"
            for letter in secret_word
        ]
        print(f"Word: {' '.join(displayed_word)}")

        # Check for victory condition
        if "_" not in displayed_word:
            print("\n🎉 Congratulations! You guessed the word correctly!")
            print(f"The word was: {secret_word}")
            return

        print(f"Remaining incorrect guesses: {max_incorrect - incorrect_guesses}")
        if guessed_letters:
            print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")

        # Get player input
        try:
            guess = input("Enter a letter: ").lower().strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nGame exited. Goodbye!")
            return

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("⚠️ Please enter a single valid letter.\n")
            continue

        if guess in guessed_letters:
            print(f"⚠️ You already guessed '{guess}'. Try a different letter.\n")
            continue

        # Add guess to guessed set
        guessed_letters.add(guess)

        # Process guess
        if guess in secret_word:
            print(f"✅ Good guess! '{guess}' is in the word.\n")
        else:
            incorrect_guesses += 1
            print(f"❌ Wrong guess! '{guess}' is not in the word.\n")

    # Game Over condition
    print("========================================")
    print("💀 Game Over! You ran out of attempts.")
    print(f"The word was: {secret_word}")
    print("========================================")


if __name__ == "__main__":
    play_hangman()
