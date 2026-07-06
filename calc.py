def add(x, y):
    return x+y
def sub(x, y):
    return x-y
def mul(x, y):
    return x*y
def div(x, y):
    return x//y
def calc():
    print("Select operation.")
    print("1.Add")
    print("2.Subtract")
    print("3.Multiply")
    print("4.Divide")
    print("5.Exit")
    choice = input("Enter choice: ")
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    if choice == '1' or choice.lower() == 'add':
        print(num1,"+",num2,"=", add(num1,num2))
    elif choice == '2' or choice.lower() == 'subtract':
        print(num1,"-",num2,"=", sub(num1,num2))
    elif choice == '3' or choice.lower() == 'multiply':
        print(num1,"*",num2,"=", mul(num1,num2))
    elif choice == '4' or choice.lower() == 'divide':
        print(num1,"/",num2,"=", div(num1,num2))
    elif choice == '5' or choice.lower() == 'exit':
        print("Exiting the calculator.")
        exit = "Exited"
        return exit
    else:
        print("Invalid input")
while exit != "Exited":
    exit = calc()