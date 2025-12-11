import time
import random
xp = 0
print('Hello there partner!')
time.sleep(0)
print('Today we are going to guess a number between 1-100')
time.sleep(0)
print(' You\'ll gain XP along the way aswell!')
time.sleep(0)
print('After each challege we will increase the number to 200, 500, then 1000! But dont worry the same goes to your XP')
time.sleep(0)
print('oh did i also mentioned you\'ll be on a limeted amount of attempts?')
time.sleep(0)
print('But don\'t worry, we will increase them after each challenge!')
time.sleep(0)
print('Let\'s begin!')
time.sleep(0)

print('What number between 1-100 am i thinking?')
att = 0
matt = 8

number = random.randint(1, 100)


for i in range(1, 100):
    
    guess = int(input("YOUR GUESS: \n"))

    if guess <1 or guess > 100:
        print('NUMBER IS OUT OF RANGE! SADLY THAT\'S A ATTEMPT!')
        att += 1

    if guess == number:
        print('YOU GOT IT!')
        if att == 1:
            xp += 1000
            print('WOW FIRST TRY TOO!')
        elif att == 2:
            xp += 800
            print('YEAH BABY 2 TRIES!')
        elif att == 3:
            xp += 700
            print('THRID TIME THE CHARM AM I RIGHT!')
        elif att == 4:
            xp += 500
            print('IN FOUR TRIES!')
        elif att == 5:
            xp += 400
            print('ONLY FIVE TRIES!')

        elif att == 6:
            xp += 300
            print('GOT IN SIX TRIES!')

        elif att == 7:
            xp += 200
            print('COMPLETED IN SEVEN TRIES!')
        elif att == 8:
            xp += 100
            print('ALMOST WHOAAA')
        else:
            print('NO MORE TRIES')

    elif guess < number:
        print('HIGHER!')
        att += 1
    elif guess > number:
        print('LOWER!')
        att +=1
    if att == matt:
        print('AWW MAN YOU RAN OUT OF TRIES')
        print(f'MY NUMBER WAS {number}')