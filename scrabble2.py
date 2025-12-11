import time
import random

title = ('SCRABBLE GAME')


print(title)

names = ("Oneso".upper(), "Rosie".upper(), "FeeFee".upper())

titles = ("legendary".upper(), "Quiet".upper(), "Crazy".upper())

personname = (names)

persontitle = (titles)

totalpoints1 = 0
totalpoints2 = 0

points = random.randint(1, 8)


for i in "Oneso" or "Rosie" or "FeeFee":
    totalpoints1 += points


for i in "Legendary", "Crazy", "Quiet":
    totalpoints2 += points

print("CHOOSE FROM: ONESO, ROSIE, FEEFEE")
while True:
    user = input("PLAYER 1: \n")
    if user.upper() in personname:
        for i in personname:
            totalpoints1 += points
        break
        
    else:
        print("INVALID")
print("CHOOSE FROM: LEGENDARY, QUIET, CRAZY")
while True:
    user2 = input("PLAYER 2: \n")
    if user2.upper() in persontitle:
        for i in persontitle:
            totalpoints2 += points
        break
    else:
        print("INVALID")

print("PLAYER 1 HAS ", totalpoints1, " POINTS!")
time.sleep(3)
print("ANDDDDDDDDDDDDD")
time.sleep(6)
print("PLAYER 2 HAS ", totalpoints2," POINTS!" )

# choose winner
if totalpoints1 > totalpoints2:
    print("PLAYER 1 WINS!")
else:
    print("PLAYER 2 WINS!")


#winner = 

#if user(points) > user2(points):
 #   print(winner)
    