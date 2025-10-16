import random
import string

max_incorrect_guesses = 6
list_of_words = ["python", "hangman", "apple", "banana", "orange"]

def choose_word(list_of_words):
    return random.choice(list_of_words)

def display_current_progress(word, guessed_letters):
    return " ".join(letter if letter in guessed_letters else "_" for letter in word)

def get_valid_guess(guessed_letters):
    while True:
        guess = input("Enter a letter: ").lower()
        if len(guess) != 1 or guess not in string.ascii_lowercase:
            print("Please enter a single alphabet letter.")
        elif guess in guessed_letters:
            print("You've already guessed that letter. Try a new one.")
        else:
            return guess

def play_hangman():
    secret_word = choose_word(list_of_words)
    guessed_letters = set()
    incorrect_guesses = 0

    print("Welcome to Hangman!")
    print(f"Guess the word one letter at a time. You can make up to {max_incorrect_guesses} incorrect guesses.\n")

    while incorrect_guesses < max_incorrect_guesses:
        progress = display_current_progress(secret_word, guessed_letters)
        print("Word: " + progress)
        print(f"Incorrect guesses left: {max_incorrect_guesses - incorrect_guesses}")
        print("Guessed letters: " + ", ".join(sorted(guessed_letters)) + "\n")

        if "_" not in progress:
            print(f"Congratulations! You guessed the word: {secret_word}")
            break

        guess = get_valid_guess(guessed_letters)
        guessed_letters.add(guess)

        if guess in secret_word:
            print("Correct guess!\n")
        else:
            incorrect_guesses += 1
            print("Incorrect guess!\n")

    else:
        print(f"Game Over. You've used all attempts. The word was: {secret_word}")

def main():
    while True:
        play_hangman()
        replay = input("\nPlay again? (y/n): ").strip().lower()
        if replay != 'y':
            print("Thanks for playing Hangman. Goodbye!")
            break
        print("\n" + "="*40 + "\n")

if __name__ == "__main__":
    main()
