from random import choice

from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine


a = CoffeeMaker()
b = MoneyMachine()
c = Menu()
is_on = True
l = c.get_items()
while is_on:
    option = input(f"what do u went {l}")
    if option == "report":
        a.report()
        b.report()
    elif option == "off":
        is_on = False
    else:
        drink = c.find_drink(option)
        if a.is_resource_sufficient(drink) and b.make_payment(drink.cost):
            a.make_coffee(drink)

