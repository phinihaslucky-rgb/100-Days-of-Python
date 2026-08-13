from itertools import count
import art
import random
import game_data

score = 0

def clear_screen():
    print("\n" * 50)

ppl_1 = random.choice(game_data.data)
name_1 = (ppl_1["name"])
followers_1 = (ppl_1['follower_count'])
description_1 = (ppl_1['description'])
country_1 = (ppl_1['country'])

ppl_2 = random.choice(game_data.data)
name_2 = (ppl_2["name"])
followers_2 = (ppl_2['follower_count'])
description_2 = (ppl_2['description'])
country_2 = (ppl_2['country'])

a = f"compare A: {name_1} , {description_1}, from {country_1} ."

b = f"against B:  {name_2} , {description_2}, from {country_2} ."

print(art.logo)

print(a)

print(art.vs)

print(b)
h = "yes"
while h == "yes":
    i = input("who has more followers? type 'A' or 'B' :").upper()

    if i == "A":
        if followers_1 > followers_2:
            score = score + 1
            # Clear previous round
            clear_screen()
            print(art.logo)
            print(f"you're right! current score : {score} ")
            # if a is right b values should shift to a and b will get randon
            name_1 = name_2
            description_1 = description_2
            country_1 = country_2
            followers_1 = followers_2

            a = f"compare A: {name_1} , {description_1}, from {country_1} ."
            ppl_2 = random.choice(game_data.data)

            name_2 = (ppl_2["name"])
            followers_2 = (ppl_2['follower_count'])
            description_2 = (ppl_2['description'])
            country_2 = (ppl_2['country'])

            b = f"against B:  {name_2} , {description_2}, from {country_2} ."

            print(a)
            print(art.vs)
            print(b)
        else:
            clear_screen()
            print(art.logo)
            print(f"sorry!, that's wrong , final score:{score}")
            h = "no"

    elif i == "B":
        if followers_2 > followers_1:
            score = score + 1
            clear_screen()
            print(art.logo)
            print(art.logo)
            print(f"you're right! current score : {score} ")
            # if b is right a values should shift to b and a will get randon
            name_2 = name_1
            description_2 = description_1
            country_2 = country_1
            followers_2 = followers_1

            b = f"against B:  {name_2} , {description_2}, from {country_2} ."

            ppl_1 = random.choice(game_data.data)

            name_1 = (ppl_1["name"])
            followers_1 = (ppl_1['follower_count'])
            description_1 = (ppl_1['description'])
            country_1 = (ppl_1['country'])

            a = f"compare A: {name_1} , {description_1}, from {country_1} ."

            print(a)
            print(art.vs)
            print(b)
        else:
            clear_screen()
            print(art.logo)
            print(f"sorry!, that's wrong , final score:{score}")
            h = "no"

    else:
        print("please print a valid letter 'a' or 'b'")
        h = "no"