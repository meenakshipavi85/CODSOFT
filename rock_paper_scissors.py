import random

choices = ["rock", "paper", "scissors"]

print("🎮 ROCK PAPER SCISSORS GAME")

while True:
    user = input("Choose rock / paper / scissors: ").lower()

    if user not in choices:
        print("❌ Invalid choice. Try again.")
        continue

    computer = random.choice(choices)
    print("Computer chose:", computer)

    if user == computer:
        print("🤝 It's a Tie!")
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print("🎉 You Win!")
    else:
        print("😢 You Lose!")

    again = input("Play again? (yes/no): ").lower()
    if again != "yes":
        print("👋 Game Over. Bye!")
        break


