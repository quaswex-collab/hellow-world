items = ["banana", "apple", "milk", "bread", "egg"]
prices = [2.23, 4.49, 5.21, 3.23, 1.99]
cart = []

def calculate_total(cart_list):
    total = 0
    for price in cart_list:
        total += price
    return total
print("Welcome! Type the item num to add to cart.\nType 'checkout to finish.'")
while True:
    print("Menu:")
    for i in range(len(items)):
        print(f"{i + 1}. {items[i]} - ${prices[i]}")
    print()

    choice = input("choose an item num or type 'checkout': ")
    if choice == "checkout":
        break
    if choice.isdigit():
        index =int(choice) - 1
        if 0 <= index < len(items):
            cart.append(prices[index])
            print(f"Added {items[index]} to cart!")
        else:
            print("Invalid item num.")
    else:
        print("Invalid input")

print("\n---Receipt---")
total = calculate_total(cart)

if len(cart) == 0:
    print("Your cart is empty.")
else:
    for i in range(len(cart)):
        print(f"item {i + 1}: ${cart[i]}")

print(f"\n\tTotal: ${total}")
print("\nThank you for shopping:)")

for i in range(1, 11):
    print(f"1 x {i} = {1 * i}")


for num in range(1, 11):
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")
    print("")


for i in range(1, 101):
    if i % 15 == 0:
        print("fizzbuzz")
    elif i % 5 == 0:
        print("buzz")
    elif i % 3 == 0:
        print("fizz")
    else:
        print(i)



students = int(input("Enter num of students: "))
scores = []

for i in range(students):
    score = float(input(f"Enter score for student{i}: "))
    scores.append(score)

highest = max(scores)
lowest = min(scores)
average = (max(scores) + min(scores)) / len(scores)

print(f"Average score: {average}")
print(f"Highest score: {highest}")
print(f"Lowest score: {lowest}")

def asd(a, b):
    return a + b
print(asd(3, 2))


num = int(input("write a num: "))
def asd(a):
    if a % 2 == 0:
        return "even"
    else:
        return "odd"
print(asd(num))

def asd(a, b ,c):
    return max(a ,b ,c)
print(asd(2, 5, 1))

for i in range(1, 21):
    print(i)