import random
import os

words = ["python", "apple", "house", "music", "river"]

chosen_word = random.choice(words)

display = ["_" for _ in chosen_word]

guessed_letters = []
lives = 6

while lives > 0 and "_" in display:

    # screen clear
    os.system("cls")

    print("=" * 50)
    print("🎮 HANGMAN GAME")
    print("=" * 50)

    print(f"❤️ Lives Left : {lives}")
    print(f"🔤 Guessed     : {' '.join(guessed_letters)}")

    print("\n📝 Word:")
    print(" ".join(display))

    print("\n" + "-" * 50)

    guess = input("👉 Enter Letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        input("\n❌ Enter only one letter. Press Enter...")
        continue

    if guess in guessed_letters:
        input("\n⚠️ Already guessed. Press Enter...")
        continue

    guessed_letters.append(guess)

    if guess in chosen_word:

        for i in range(len(chosen_word)):
            if chosen_word[i] == guess:
                display[i] = guess

        input("\n✅ Correct! Press Enter...")

    else:

        lives -= 1
        input(f"\n❌ Wrong! Lives Left: {lives}. Press Enter...")

# Final Screen
os.system("cls")

print("=" * 50)

if "_" not in display:

    print("🏆 YOU WON!")
    print("\nWord:")
    print(" ".join(display))

else:

    print("💀 GAME OVER")
    print(f"\nCorrect Word: {chosen_word}")

print("=" * 50)