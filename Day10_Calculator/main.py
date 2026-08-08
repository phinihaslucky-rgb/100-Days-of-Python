import art
print(art.logo)
n = "yes"

a = float(input("what's the first number?  "))
while n == "yes":
#functions - addition ,subtract, multiply and divide
    def add(n1, n2):
        return n1 + n2
    def sub(n1, n2):
        return n1 - n2
    def mult(n1 , n2):
        return n1 * n2
    def div(n1,n2):
        return n1 / n2

#dd these 4 functions into a dictionary as the values. Keys = "+", "-", "*", "/"
    mathematical_operator = {
        "+" : add,
        "-" : sub,
        "*" : mult,
        "/" : div,
    }

    print("+")
    print("-")
    print("*")
    print("/")
    c = input("pick one operation :")
    b = float(input("what's the next number? "))

    for i in mathematical_operator:
        if i == c:
            ans = mathematical_operator[i](a , b )

    print(f"{a} {c} {b} = {ans} ")
    output = input(f"type 'y' to continue calculating with {ans} , or type 'n' to start a new calculator :" )

    if output == "y":
        a = ans
        b = 0
    else:
        a = 0
        b = 0
        print(art.logo)
        a = float(input("what's the first number?  "))
