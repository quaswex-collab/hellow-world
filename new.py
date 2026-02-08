def operation(num1, num2, choice):
    if choice == 1:
        return  num1 + num2
    elif choice == 2:
        return num1 - num2
    elif choice == 3:
        return num1 * num2
    elif choice == 4:
        return num1 / num2


while True:
    print("Choose an operation.")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Quit")

    choice = int(input("Enter (1-5): "))
    if choice == 5:
        break

    num1 = int(input("write a 1st number: "))
    num2 = int(input("write a 2nd number: "))

    print(f"result: ",operation(num1, num2,choice))