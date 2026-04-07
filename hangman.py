import random

words = ["python", "java", "apple", "house", "chair"]
word = random.choice(words)

guessed_word = ["_"] * len(word)
attempts = 6
guessed_letters = []

print("🎮 Welcome to Hangman Game!")

while attempts > 0 and "_" in guessed_word:
    print("\nWord:", " ".join(guessed_word))
    print("Attempts left:", attempts)
    print("Guessed letters:", ", ".join(guessed_letters))
    
    guess = input("Enter a letter: ").lower()
    
    # Validation
    if len(guess) != 1 or not guess.isalpha():
        print("❗ Enter only one letter!")
        continue
    
    if guess in guessed_letters:
        print("⚠ Already guessed!")
        continue
    
    guessed_letters.append(guess)
    
    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
        print("✅ Correct!")
    else:
        attempts -= 1
        print("❌ Wrong!")

# Final result
if "_" not in guessed_word:
    print("\n🎉 You Win! Word:", word)
else:
    print("\n💀 Game Over! Word was:", word)