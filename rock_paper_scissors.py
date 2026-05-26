import random

print("===================")
print("Rock Paper Scissors")
print("===================")
print(" ")

print("1) ✊")
print("2) ✋")
print("3) ✌️")
while True: #to keep the game repeating without having to rerun the file everytime
    #Obtaining the players input and the CPU's input
    player = int(input("Pick a number: "))
    computer = random.randint(1, 3)
    print(" ")

    #Comparing the CPU and the players input to determine the winner
    if player == computer: #They've tied
        #This prints the proper emoji that the player played when the choices are revealed
        if player == 1:
            print("You chose: ✊")
        elif player == 2:
            print("You chose: ✋")
        else:
            print("You chose: ✌️")

    #This prints the proper emoji that the CPU played when the choices are revealed
        if computer == 1:
            print("CPU chose: ✊")
        elif computer == 2:
            print("CPU chose: ✋")
        else:
            print("CPU chose: ✌️")

        print("Its a tie!")
        print(" ")
    elif player == 1 and computer == 3: #player throws rock and CPU throws scissors
        #This prints the proper emoji that the player played when the choices are revealed
        if player == 1:
            print("You chose: ✊")
        elif player == 2:
            print("You chose: ✋")
        else:
            print("You chose: ✌️")

        #This prints the proper emoji that the CPU played when the choices are revealed
        if computer == 1:
            print("CPU chose: ✊")
        elif computer == 2:
            print("CPU chose: ✋")
        else:
            print("CPU chose: ✌️")

        print("The player won!")
        print(" ")
    elif player == 3 and computer == 2: #player throws scissors and CPU throws paper
        #This prints the proper emoji that the player played when the choices are revealed
        if player == 1:
            print("You chose: ✊")
        elif player == 2:
            print("You chose: ✋")
        else:
            print("You chose: ✌️")

        #This prints the proper emoji that the CPU played when the choices are revealed
        if computer == 1:
            print("CPU chose: ✊")
        elif computer == 2:
            print("CPU chose: ✋")
        else:
            print("CPU chose: ✌️")

        print("The player won!")
        print(" ")
    elif player == 2 and computer == 1: #player throws paper and CPU throws rock
        #This prints the proper emoji that the player played when the choices are revealed
        if player == 1:
            print("You chose: ✊")
        elif player == 2:
            print("You chose: ✋")
        else:
            print("You chose: ✌️")

        #This prints the proper emoji that the CPU played when the choices are revealed
        if computer == 1:
            print("CPU chose: ✊")
        elif computer == 2:
            print("CPU chose: ✋")
        else:
            print("CPU chose: ✌️")

        print("The player won!")
        print(" ")
    else:
        #This prints the proper emoji that the player played when the choices are revealed
        if player == 1:
            print("You chose: ✊")
        elif player == 2:
            print("You chose: ✋")
        else:
            print("You chose: ✌️")

        #This prints the proper emoji that the CPU played when the choices are revealed
        if computer == 1:
            print("CPU chose: ✊")
        elif computer == 2:
            print("CPU chose: ✋")
        else:
            print("CPU chose: ✌️")

        print("The CPU won!")
        print(" ")
    
