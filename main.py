
import random
computer = random.choice([-1,1,0])
youstr = input("Enter your choice : ")
youDict = {
    "s":1,
    "w":-1,
    "g":0
}
reverseDict = {
    1 : "snake",
    -1 : "water",
    0: "gun"
}
yourchoice = youDict[youstr]

print(f"you choose {reverseDict[yourchoice]}\ncomputer choose {reverseDict[computer]}")
if (computer == yourchoice):
    print("it's draw")
else:
    if(computer == -1 and yourchoice == 1):
        print("you win !")
    elif(computer == -1 and yourchoice == 0):
        print("you lose !")
    elif(computer == 1 and yourchoice == -1):
        print("you lose!")
    elif(computer == 1 and yourchoice == 0):
        print("you win !")
    elif(computer == 0 and yourchoice == -1):
        print("you win!")
    elif(computer == 0 and yourchoice == 1):
        print("you lose!")
    else:
        print("something went wrong!")