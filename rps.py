import random
Player_choice=input("rock,papper,scissors ")
possible_decisions=["paper","rock","scissors"]
computer_choice=random.choice(possible_decisions)
print(computer_choice)
if Player_choice=="paper" and computer_choice=="scissors":
    print("Computer wins it")
elif Player_choice=="rock" and computer_choice=="paper":
    print("Computer wins it")
elif Player_choice=="scissors" and computer_choice=="rock":
    print("Computer wins it")
elif Player_choice==computer_choice:
    print("it is a Draw")
else:
    print("player won")