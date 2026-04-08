# importing the random module to enable random choice for the computer
import random
# welcoming the user and prompting for their choice
print("Welcome to Rock, Paper, and Scissors! Enter your choice:\n")
# getting user input
user_selection = input()
user_selection.lower()
options = ["rock","paper","scissors"]
computer_selection = random.choice(options)
# determining the outcome of the game based on user and computer selections
if user_selection == "rock" and computer_selection == "rock":
    print(user_selection)
    print(computer_selection)
    print("It's a draw.")
elif user_selection == "rock" and computer_selection == "paper":
    print(user_selection)
    print(computer_selection)
    print("Computer wins!")
elif user_selection == "rock" and computer_selection == "scissors":
    print(user_selection)
    print(computer_selection)
    print("You win!")
elif user_selection == "paper" and computer_selection == "rock":
    print(user_selection)
    print(computer_selection)
    print("You win!")
elif user_selection == "paper" and computer_selection == "paper":
    print(user_selection)
    print(computer_selection)
    print("It's a draw.")
elif user_selection == "paper" and computer_selection == "scissors":
    print(user_selection)
    print(computer_selection)
    print("Computer wins!")
elif user_selection == "scissors" and computer_selection == "rock":
    print(user_selection)
    print(computer_selection)
    print("Computer wins!")
elif user_selection == "scissors" and computer_selection == "paper":
    print(user_selection)
    print(computer_selection)
    print("You win!")
elif user_selection == "scissors" and computer_selection == "scissors":
    print(user_selection)
    print(computer_selection)
    print("It's a draw.")
else:
    print("Invalid Input")
# overall game logic complete