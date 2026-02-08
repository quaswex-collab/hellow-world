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