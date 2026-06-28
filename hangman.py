import random

def play_hangman():
    # 1. LISTS: A list of words for the game
    words = ['python', 'programming', 'developer', 'computer', 'learning']
    
    # 2. RANDOM: Choosing a random word from the list
    secret_word = random.choice(words)
    
    # 3. LISTS: Tracking guessed letters
    guessed_letters = []
    attempts = 6  # Number of wrong turns allowed

    print("=== WELCOME TO HANGMAN ===")
    print(f"The word has {len(secret_word)} letters. Good luck!")

    # 4. WHILE LOOP: Keeps the game running until attempts run out or player wins
    while attempts > 0:
        
        # 5. STRINGS & LOOPS: Building the hidden word display (e.g., p _ t h _ n)
        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        
        print("\nWord: " + display_word.strip())
        print(f"Attempts remaining: {attempts}")
        
        # Win Condition: If there are no underscores left, the player won
        if "_" not in display_word:
            print("\n🎉 Congratulations! You guessed the word correctly! 🎉")
            break

        # Getting player input
        guess = input("Guess a letter: ").lower()

        # 6. IF-ELSE: Validating the user input
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter a single letter.")
            continue
        
        if guess in guessed_letters:
            print("You already guessed that letter. Try another one!")
            continue

        # Adding the guessed letter to our list
        guessed_letters.append(guess)

        # 7. IF-ELSE: Checking if the letter is in the secret word
        if guess in secret_word:
            print(f"Good job! '{guess}' is in the word.")
        else:
            print(f"Oops! '{guess}' is not in the word.")
            attempts -= 1  # Reduce a life for a wrong guess

    # Lose Condition (Executed if the while loop finishes without a 'break')
    else:
        print(f"\n😢 Game Over! You ran out of attempts. The word was: '{secret_word}'")

# Start the game
if __name__ == "__main__":
    play_hangman()