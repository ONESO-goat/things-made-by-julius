import time
import random
import turtle

# Character stats
Rosie = 0
Oneso = 0
GleeGlee = 0
TrayTray = 0
coin = 0

print('================')
print('The Starting Day')
print('================')

# ===== ONESO INTRO =====
q1 = (
    "[THE LEGEND ONESO]: Hey There! I have a very quick question... "
    "How cool is Oneso?\n"
    "1) Amazing\n"
    "2) Super Amazing\n"
)
while True:
    try:
        answer = int(input(q1))
        if answer == 1:
            print("[THE LEGEND ONESO]: Well wasn’t that the easiest thing ever to answer? Stay put, I'll be back!")
            Oneso += 3
            time.sleep(3)
            break
        elif answer == 2:
            print("[THE LEGEND ONESO]: You’re even more amazing, my friend! Stay put, I'll be back!")
            Oneso += 5
            time.sleep(3)
            break
        else:
            print("Invalid choice, try again!")
    except ValueError:
        print("Please enter a number (1 or 2).")

# ===== ROSIE INTRO =====
target = 1
while True:
    try:
        guess = int(input("[ROSIE]: Hey there partner! Can you guess my favorite number between (1–9)?\n"))
        if guess > target:
            print("[ROSIE]: Go lower fellow!")
        elif guess < target:
            print("[ROSIE]: Come on, you're soooo close!!")
        else:
            print("[ROSIE]: Niceeeeeee, you know me too well new guy!")
            time.sleep(2)
            break
    except ValueError:
        print("Please enter a number!")

print("[ROSIE]: Wanna know why that's my favorite number? (yes/no)")
YahNo = input().lower()

if YahNo == "yes":
    print("[ROSIE]: Because there’s only 1 daisy baby WOOOOOOOO!")
elif YahNo == "no":
    print("[ROSIE]: Did you just say no to me!!!")
    time.sleep(2)
else:
    print("Invalid answer... but okay.")

input("\n(Press Enter to continue...)")
print("[ROSIE]: I WILL KILL YOU FOR DENYING ROSIE!")
time.sleep(3)
print("[ROSIE]: But, before I do that, I'll let you have 1 more chance...")

# ===== ROSIE QUESTION AGAIN =====
answer = input("Want to know why, cough, 1 is my favorite number? (yes/no)\n").lower()

if answer == "yes":
    print("[ROSIE]: GLAD YOU ASKED SO KINDLY! IT'S BECAUSE THERE'S ONLY 1 ROSIE!!")
    Rosie += 1

elif answer == "no":
    print("[ROSIE]: You know what...")
    time.sleep(2)
    print("Here’s a coin.")
    time.sleep(2)
    print("I want you to flip the coin...")
    time.sleep(2)
    print("You get heads, I’ll leave you alone...")
    time.sleep(2)
    print("[ROSIE]: Butttttt...")
    time.sleep(2)
    print("[ROSIE]: Get tails..........")
    time.sleep(2)
    print("[RoSiE33]: YOU DIEEEEEEEE")
    time.sleep(2)
    print("[ROSIE]: Here’s a coin.")
    time.sleep(2)
    print("[ROSIE]: I’ll let you keep it as an apology.")
    time.sleep(2)
    print("[ROSIE]: If you live, of course...")
    time.sleep(2)

    # Simulate a coin flip
    flip = random.choice(["heads", "tails"])
    print(f"*The coin lands on {flip.upper()}*")
    time.sleep(2)

    if flip == "tails":
        print("[ROSIE]: AHHH AHHHH AHHHH")
        time.sleep(1)
        print("[ROSIE]: DIEEEEEE")
    else:
        print("[ROSIE]: Seems to be your lucky day.")
        time.sleep(1)
        print("[ROSIE]: Keep the change.")

    coin += 1
    print(f"YOU GAIN +{coin} COIN(S)")
else:
    print("[ROSIE]: That’s not even a valid answer...")
    time.sleep(2)

time.sleep(2)
print("[THE LEGEND ONESO]: What in the world is going on here!?")
