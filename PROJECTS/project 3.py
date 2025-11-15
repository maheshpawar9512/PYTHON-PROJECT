#THIS IS MY THIRD PYTHON PROJECT 
#PROJECT NAME : ROCK PAPER SCISSOR
"""PYTHON PROJECT"""

import random
item_list = ["rock","paper","scissor"]

user_choice = input("Enter your move = rock , paper , scissor = ")
comp_choice = random.choice(item_list)

print(f"user_choice = {user_choice},computer choice = {comp_choice}")

if user_choice == comp_choice:
    print("both chooses same:match tie")
elif user_choice ==   "rock":  
    if comp_choice == "paper":
        print("paper covers rock = computer win")
    else:
        print("rock smashesh scissor = you win")
elif user_choice == "paper":
    if comp_choice=="scissor":
     print("scissor cuts paper,computer win") 
    else:
        print("paper covers rock,you win")        