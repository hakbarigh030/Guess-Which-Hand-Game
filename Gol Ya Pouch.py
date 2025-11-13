import random

print("Welcome to 'Gol Ya Pouch Game'!")
print("Gol is in my hand and you have to find it by your chance! :-D")
userSide = int(input("Give me your idea, do you think Gol is in my left hand or in right? (Left Hande = 0 and Right Hand = 1): "))

leftHand = 0
rightHand = 1
systemSide = random.randint(0, 1)

if userSide == systemSide:
    print("You won! :-(")
else:
    print("Haha! you loossee! :-D")
