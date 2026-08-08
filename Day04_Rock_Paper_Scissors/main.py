rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
import random

game_images = [rock, paper ,scissors]
result = int(input("enter you choose , type 0 for rock, type 1 for paper , type 2 for scissors \n"))
print("my choose :")
if result >= 0 and result <= 2:
    print(game_images[result])
else:
    print("enter a valid number")

print("computer choose :")
comp = random.randint(0,2)
print(game_images[comp])

if result >=3 or result < 0:
    print("you entered a invalid input")
elif result == 2 and comp == 0:
    print("you loss the game")
elif result == 0 and comp == 2:
    print("you won the game")
elif result > comp:
    print("you won the game")
elif comp > result:
    print("you loss the game")
else:
    print("its an draw")

"""
result = int(input("enter you choose , type 0 for rock, type 1 for paper , type 2 for scissors \n"))
if result == 0:
    print(rock)
elif result == 1:
    print(paper)
elif result == 2:
    print(scissors)
else:
    print("enter a valid number")

r = random.randint(0,2)
if r == 0:
    print("computer choose")
    print(rock)
elif r == 1:
    print("computer choose")
    print(paper)
else:
    print("computer choose")
    print(scissors)

if result == r:
    print("draw")
elif result == 0 and r == 1:
    print("you lost the game")
elif result == 0 and r ==  2:
    print("you won the game")
elif result == 1 and r == 0:
    print("you won the game")
elif result == 1 and r == 2:
    print("you lost the game")
elif result == 2 and r == 0:
    print("you lost the game")
elif result == 2 and r == 1:
    print("you won the game")
else:
    print("invalid choose") 
"""