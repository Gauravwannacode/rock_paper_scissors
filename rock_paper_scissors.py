import random

options = ("rock", "paper", "scissors")


print("Game of rock paper scissors against computer")
print("--------------------------------------------")
print("First one to get to 5 points win!, Good luck")
print("Note:type in (quit) to leave the game anytime\n")


player_score = 0
comp_score = 0

while comp_score < 5 and player_score < 5:
    player = None
    computer = random.choice(options)
    
    while player not in options:
        player = input("Choose an option(rock, paper, scissors): ").lower()
        print("Invalid input!")
    
    print(f"Player choose {player}")
    print(f"Computer choose {computer}")

    if player == "quit":
        break

    
    if player == computer:
        print(f"It's a tie!, the score is {player_score} - {comp_score}")
    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        player_score += 1
        print(f"You win!, the score is {player_score} - {comp_score}")
    else:
        comp_score += 1
        print(f"You lose!, the score is {player_score} - {comp_score}")


if comp_score == 5:
    print("------------------")
    print("You lost the game!")
else:
    print("-----------------")
    print("You won the game!")
