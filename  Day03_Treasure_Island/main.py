print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
print("you\'r at middle of the road.")
# back slach \ is to escape the line \n -> run in next line
d = input(' where do you want to go? "left" or "right"\n ' ).lower()
if d == "left":
    print("you came to the beach ")
    p = input('you want to "swim" or "wait" for a  boat \n').lower()
    if p == "wait":
        print("here the boat get in, after few min u found an island,  u "
              "gone in side the island , u found a cave in an island , u  went inside"
              "and u end up with 3 doors")
        a = input('you want to go on which door "red" or "yellow" or "blur"\n ').lower()
        if a == "yellow":
            print("you win the treasure")
        elif a == "red":
            print("opps.. dragon - game over")
        else:
            print("opps.. fire - game over")
    else:
        print(" opps.. shark - game over")
else:
    print(" u  fell into a whole - game over")
