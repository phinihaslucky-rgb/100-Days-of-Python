# TODO-1: Ask the user for input
import art
print(art.logo)
# TODO-2: Save data into dictionary {name: price}
from tkinter.font import names

blind_auction = {}

def higher_bit(p):
    winner = ""
    high = 0
    for i in blind_auction:
        bit = blind_auction[i]
        if bit > high:
            high = bit
            winner = i
    print(f"the winner is {winner} with bidders of {high}")
h = "yes"
while h == "yes":
    name = input("what is your name?")
    price = int(input("what's your bit?  $" ))
    blind_auction[name] = price
    h = input("is there any other bidders? type yes or no")
    if h == "no":
        higher_bit(blind_auction)
    else:
        print("\n" * 100)
# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary
