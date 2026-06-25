
import random

words = ["apple", "tiger", "house", "chair", "pizza"]
word = random.choice(words)
guessed_letters = []
wrong_guesses = 0
max_wrong = 6
display_word = ["_"] * len(word)  

print("Welcome to Hangman")

while wrong_guesses < max_wrong and "_" in display_word:
    print("\nWord:", " ".join(display_word))  
    print("Wrong guesses left:", max_wrong - wrong_guesses)

    guess = input("Guess a letter: ").lower() 
    if guess in guessed_letters:  
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        for i in range(len(word)): 
            if word[i] == guess:
                display_word[i] = guess
    else:                          
        print("Wrong!")
        wrong_guesses += 1


if "_" not in display_word:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nGame over! The word was:", word)