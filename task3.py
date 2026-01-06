import random

user_score = 0
computer_score = 0

choices = ["rock", "paper", "scissors"]

print("Welcome to Rock–Paper–Scissors")

while True:
    user_choice = input("\nEnter rock, paper, or scissors: ").lower()

    if user_choice not in choices:
        print("Invalid choice. Try again.")
        continue

    computer_choice = random.choice(choices)

    print(f"You chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")

    if user_choice == computer_choice:
        print("It's a tie.")
    elif user_choice == "rock" and computer_choice == "scissors":
        print("You win.")
        user_score += 1
    elif user_choice == "paper" and computer_choice == "rock":
        print("You win.")
        user_score += 1
    elif user_choice == "scissors" and computer_choice == "paper":
        print("You win.")
        user_score += 1
    else:
        print("You lose.")
        computer_score += 1

    print(f"Score → You: {user_score}  Computer: {computer_score}")

    play_again = input("Play again? (yes/no): ").lower()
    if play_again != "yes":
        break

print("\nFinal Score:")
print(f"You: {user_score}  Computer: {computer_score}")
print("Thanks for playing!")
