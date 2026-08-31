import random
from database import save_game

# 5 predefined words
WORDS = ["python", "computer", "program", "keyboard", "internet"]

MAX_WRONG_GUESSES = 6


def display_word(word, guessed_letters):
    """Return the word with unguessed letters hidden."""
    result = []

    for letter in word:
        if letter in guessed_letters:
            result.append(letter)
        else:
            result.append("_")

    return " ".join(result)


def play_game():
    player_name = input("Enter your name: ").strip()

    if not player_name:
        player_name = "Player"

    word = random.choice(WORDS)
    guessed_letters = []
    wrong_guesses = 0

    print("\n================================")
    print("          HANGMAN GAME")
    print("================================")
    print("Guess the word one letter at a time.")
    print(f"You have {MAX_WRONG_GUESSES} incorrect guesses.")
    print()

    while wrong_guesses < MAX_WRONG_GUESSES:
        print("Word:", display_word(word, guessed_letters))
        print("Guessed letters:",
              " ".join(guessed_letters) if guessed_letters else "None")
        print(f"Wrong guesses: {wrong_guesses}/{MAX_WRONG_GUESSES}")

        # Check for a win
        if all(letter in guessed_letters for letter in word):
            print("\nCongratulations! You won!")
            print("The word was:", word)

            save_game(
                player_name,
                word,
                True,
                wrong_guesses,
                guessed_letters
            )

            return

        guess = input("Guess a letter: ").lower().strip()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one letter.\n")
            continue

        # Prevent duplicate guesses
        if guess in guessed_letters:
            print("You already guessed that letter.\n")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Correct!\n")
        else:
            wrong_guesses += 1
            print("Wrong guess!\n")

    print("================================")
    print("            GAME OVER")
    print("================================")
    print("The word was:", word)

    save_game(
        player_name,
        word,
        False,
        wrong_guesses,
        guessed_letters
    )


if __name__ == "__main__":
    play_game()