import random

item__list = ["Rock", "Paper", "Scissor"]

user__choice = input("Enter your choice : Rock, Paper, Scissor :")
Computer__choice = random.choice(item__list)

print(f"User_choice : {user__choice},    Computer_choice : {Computer__choice}")


if(user__choice == Computer__choice):
    print("Game is Tie !! ")
    
elif(user__choice == "Rock" and Computer__choice == "Paper"):
    print("Paper cover the rock so, :  Computer Wins ||")

elif(user__choice == "Rock" and Computer__choice == "Scissor"):
    print(" Rock damage the scissor so,  : Congratulation you wins !! ")

elif(user__choice == "Paper" and Computer__choice == "Rock"):
    print("Paper cover the rock so, :  Congratulation you wins !! ")

elif(user__choice == "Paper" and Computer__choice == "Scissor"):
    print("Scissor cut the paper so, :  Computer Wins ||")

elif(user__choice == "Scissor" and Computer__choice == "Rock"):
    print("Rock damage the scissor so, :  Computer wins || ")

elif(user__choice == "Scissor" and Computer__choice == "Paper"):
    print("Scissor cut the paper so, :  Congratulation you wins !! ")

else:
    print("Invalid Choice !! Please choose from Rock, Paper, Scissor only !! ")
    

print("Thanks for playing the game !! ")