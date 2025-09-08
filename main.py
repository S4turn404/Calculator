#Write a program to make a calculator : For making a calculator 
#create four functions add, subtract, multiply, divide. Ask for a choice from users which operation they want to perform. 
#Take user input whatever operation they want to perform And call that function accordingly.

def add(a,b):
    return a + b

def subtract(a,b):
    return a - b

def multiply(a,b):
    return a * b

def divide(a,b):
    return a / b

operation = input("Enter an operation symbol: ")
value = float(input("Enter value a: "))
value2 = float(input("Enter value b: " ))

if operation == "+":
    print(add(value,value2))
elif operation == "-":
    print(subtract(value, value2))
elif operation == "*":
    print(multiply(value, value2))
elif operation == "/":
    print(divide(value, value2))
else:
    print("Enter a valid symbol.")