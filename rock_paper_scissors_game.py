import random
choose = ("rock", "paper", "scissors")
player = None
computer = random.choice(choose)
while player not in choose:
    print("invalid input")
    player = input("Enter your choice (rock, paper, scissors): ")   
print(f"you choose {player}")
print(f"computer choose {computer}")
if player ==  computer:
    print("its a tie")
elif player == "rock" and  computer == "scissors":
    print("you win")
elif player == "scissors" and computer == "paper":
    print("you win")
elif player == "paper" and computer == "rock":
    print("you win")    
else:
    print("you lose !")
print("thank you for playing the game !")


