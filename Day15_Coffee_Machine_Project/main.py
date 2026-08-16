from multiprocessing.connection import answer_challenge

MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

quarters = 0.25
dimes = 0.10
nickles = 0.05
pennies = 0.01
global ans
def go():
    print("please insert coins.")
    a = int(input("how many quarters?"))
    b = int(input("how many dimes?"))
    c = int(input("how many nickles?"))
    d = int(input("how many pennies?"))
    ans = (quarters * a) + (dimes * b) + (nickles * c) + (pennies * d)
    return ans
money = 0
is_on = True
while is_on:
    o = input("what would you like? (espresso/latte/cappuccino):")

    if o == "report":
        for i in resources:
            print(f"{i} : {resources[i]}")
        print(f"Money : ${money}")
    elif o == "off":
        is_on = False
    elif o == "espresso":
        if MENU["espresso"]["ingredients"]["water"] > resources["water"]:
            print("Sorry there is no enough water.")
        elif MENU["espresso"]["ingredients"]["coffee"] > resources["coffee"]:
            print("Sorry there is no enough coffee.")
        #elif MENU["espresso"]["ingredients"]["milk"] > resources["milk"]:
           # print("Sorry there is no enough milk.")
        else:
            l = go()
            if l >= MENU["espresso"]["cost"]:
                resources["water"] = resources["water"] - MENU["espresso"]["ingredients"]["water"]
                resources["coffee"] = resources["coffee"] - MENU["espresso"]["ingredients"]["coffee"]
                #resources["milk"] = resources["milk"] - MENU["espresso"]["ingredients"]["milk"]
                amount = l - MENU["espresso"]["cost"]
                print(f"Here is ${round(amount, 3)} in change.")
                print("Here is your espresso ☕️. Enjoy!")
                money = money + 1.5
                amount = 0
                l = 0
                ans = 0
            else:
                print("Sorry that's not enough money. Money refunded.")
    elif o == "latte":
        if MENU["latte"]["ingredients"]["water"] > resources["water"]:
            print("Sorry there is no enough water.")
        elif MENU["latte"]["ingredients"]["coffee"] > resources["coffee"]:
            print("Sorry there is no enough coffee.")
        elif MENU["latte"]["ingredients"]["milk"] > resources["milk"]:
            print("Sorry there is no enough milk.")
        else:
            l = go()
            if l >= MENU["latte"]["cost"]:
                resources["water"] = resources["water"] - MENU["latte"]["ingredients"]["water"]
                resources["coffee"] = resources["coffee"] - MENU["latte"]["ingredients"]["coffee"]
                resources["milk"] = resources["milk"] - MENU["latte"]["ingredients"]["milk"]
                amount = l - MENU["latte"]["cost"]
                print(f"Here is ${round(amount,3)} in change.")
                print("Here is your latte ☕️. Enjoy!")
                money = money + 2.5
                amount = 0
                l = 0
                ans =0
            else:
                print("Sorry that's not enough money. Money refunded.")
    elif o == "cappuccino":
        if MENU["cappuccino"]["ingredients"]["water"] > resources["water"]:
            print("Sorry there is no enough water.")
        elif MENU["cappuccino"]["ingredients"]["coffee"] > resources["coffee"]:
            print("Sorry there is no enough coffee.")
        elif MENU["cappuccino"]["ingredients"]["milk"] > resources["milk"]:
            print("Sorry there is no enough milk.")
        else:
            l = go()
            if l >= MENU["cappuccino"]["cost"]:
                resources["water"] = resources["water"] - MENU["cappuccino"]["ingredients"]["water"]
                resources["coffee"] = resources["coffee"] - MENU["cappuccino"]["ingredients"]["coffee"]
                resources["milk"] = resources["milk"] - MENU["cappuccino"]["ingredients"]["milk"]
                amount = l - MENU["cappuccino"]["cost"]
                print(f"Here is ${round(amount,3)} in change.")
                print("Here is your cappuccino ☕️. Enjoy!")
                money = money + 3.0
                amount = 0
                l = 0
                ans = 0
            else:
                print("Sorry that's not enough money. Money refunded.")
    else:
        print("please enter either espresso/latte/cappuccino ")