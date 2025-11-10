import random

# Step 1: Word list
words = ["python", "apple", "computer", "program", "school"]

# Step 2: Randomly choose a word
word = random.choice(words)

# Step 3: Initialize variables
guessed_letters = []
attempts = 6

# Step 4: Function to display progress
def display_word(word, guessed_letters):
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display

# Step 5: Main game loop
while attempts > 0:
    print("\nWord:", display_word(word, guessed_letters))
    print("Attempts left:", attempts)
    
    guess = input("Guess a letter: ").lower()
    
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue
    
    guessed_letters.append(guess)
    
    if guess in word:
        print("Good guess!")
    else:
        print("Wrong guess!")
        attempts -= 1
    
    if all(letter in guessed_letters for letter in word):
        print("\n You guessed the word:", word)
        break
else:
    print("\n Out of attempts! The word was:", word)
