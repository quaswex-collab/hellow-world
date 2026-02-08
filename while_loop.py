n = 1
while n <= -10: # True
    print(n)  # Run body
    n = n - 1

n = 1
while n <= 10:
    if n == 6:
        break
    print(n)
    n += 1

n = 0
while n < 5:
    n += 1
    if n  % 2 == 0:
        continue
    print(n)


text = ""
while text.lower() != "quit":
    text = input("Type something (or 'quit'): ")
    print("You typed", text)     # nonstop asking


a = False
running = True
while running:
    if some_condition:
        running = False



i = 1
while i <= 3:
    j = 1
    while j <= 2:
        print(f"i = {i}", j = {j})
        j += 1
    i += 1




n = 1
while n <= 5:
    print(n)
    n += 1

n = 5
while n >= 1:
    print(n)
    n = n - 1


n = 2
while n <= 20:
    if n % 2 == 0:
        print(n)
        n += 2



password = ""
while password != "apple":      # ( != ) NOT EQUAL TO a ((!=) = (==)) same
    password = input("enter your password: ")
print("Welcome!")



i = 10
while i >= 1:
    print(i)
    i -= 1  # i = i - 1

a = ""
while a != "q":
    a = input("press a button: ")
print(a)

import random
i = 0
while i != 6:
    i = print(random)
print(i)


alive = True
while alive:
    choice = input("left or right?: ")
    if choice == "right":
        print("Good job! keep going...")
    elif choice == "left":
        print("keep going!")
    else:
        print("You're dead!")
        alive = False
print("Game Over!")



import random
choices = ["l", "r"]
while True:
    choice = random.choice(choices)
    user = input("left or right (l/r)")
    if not user == choice:
        print("Death")
        break
    else:
        print("You are alive")
        continue


import random

num = random.randint(1,11)
tries = 5

while tries > 0:
    choice = int(input("Guess the num: "))
    if choice == num:
        print("Correct")
        break
    elif choice > num:
        print("Too high!")
    elif choice < num:
        print("It's too low!")

    tries -= 1  # Reducing tries
i = 1
while i != 10:
    i += 2