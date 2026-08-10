import art
print(art.logo)
ans = 70
b = 5
a = 10
print("welcome to the number guessing game!")
print("i'm thinking number between 0 and 100.")

o = input("choose a difficulty . type 'easy' or 'hard' :")
if o == "easy":
    for i in range(1 , 11):
        def easy():
            global a
            print(f"you have {a} attempts remaining to guess a number.")
            e = int(input("Make a guess:"))
            if e < ans:
                print("too low, guess again.")
                a = a -1
                return  a
            elif e > ans:
                print("too high, guess again.")
                a = a - 1
                return a
            else:
                print("you guess is correct , win!")
                return 0
        if a == 0:
            break
        else:
            a = easy()
else:
    for i in range(1 , 6):
        def hard():
            global b
            print(f"you have {b} attempts remaining to guess a number.")
            e = int(input("Make a guess:"))
            if e < ans:
                print("too low, guess again.")
                b = b -1
                return  b
            elif e > ans:
                print("too high, guess again.")
                b = b - 1
                return b
            else:
                print("you guess is correct , win!")
                return 0
        if b == 0:
            break
        else:
            b = hard()

print("you have run out of guess , you lose")