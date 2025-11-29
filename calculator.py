import math
def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    if b==0:
        return "Error: Division by zero"
    return a/b

def sqrt_num(a):
    return math.sqrt(a)



print("------Simple Calculator--------")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("5. Square root")

choice=input("Enter Choice (1-5):")
if choice=="5":
    num=float(input("Enter the number: "))
    print("Result:",sqrt_num(num))

else:
    num1= float(input("Enter First Number: "))
    num2=float(input("Enter Second Number: "))

    if choice=="1":
        print("Result: ", add(num1,num2))
    elif choice=="2":
        print("Result: ",subtract(num1,num2))
    elif choice == "3":
        print("Result:", multiply(num1, num2))
    elif choice == "4":
        print("Result:", divide(num1, num2))

    else:
        print("Invalid choice")


    