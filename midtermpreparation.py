# MID-TERM PREPARATION 

print("Hello world" + "David")
print("David")
print("Hello!\nMy name is khishigdawaa.\n\t-Im 20 years old.\n\t-I am a student of software engineer")

# VARIABLES
a = "asd"
print(type(a))
b = int("1")
print(type(b))
c = 3.14
print(type(c))
d = bool(1)
print(type(d))

a = "asd"
b = 2
c = 3.14
d = bool(1)
qwe = a + b
print(type(qwe))
print

# Data Types

a = "Hello"
b = int(10)
c = float(3.14)
d = 1

print(type(a))
print(type(b))
print(type(c))
print(bool(d))
print(len(a))

a_to_list = b
b_to_float = c
c_to_int = d
d_to_int = a

print(list(a))
print(float(b))
print(int(c))
print(int(bool(d)))

# Input/Mathematical Operators

a = input("What is your name?: ")
print(f"Hello{a}!")

num1 = int(input("Write 1st number: "))
num2 = int(input("Write second number: "))
print("sum!: ", num1 + num2)
print("Difference!: ", num1 - num2)
print("Multiplication!: ", num1 * num2)

Celsius = int(input("What is  the temperature in celsius?: "))
F = (Celsius * 9/5) + 32
print("Result!: ", F)

word = input("Write a word you like!: ")
print(len(word))
print("1st letter:", word[0])
print("last letter:", word[-1])

num = int(input("Write a number!: "))
if num % 2 == 0:
    print("This number is even!")
else:
    print("This number is odd!")

# CONDITIONAL STATEMENTS

user = int(input("What is your age?"))
if user >= 18:
    print("You're an adult!")
else:
    print("You're a minor!")

num = int(input("Write a number!"))
if num > 0:
    print("positive")
elif num == 0:
    print("it's zero")
else:
    print("negative")
user = input("What is your name?: ")
if user == "admin":
    password = input("Hello! Enter your password: ")
    if password == "1234":
        print("Access granted.")
    else:
        input("Wrong password!: ")
        if password == "1234":
            print("Access granted!")
        else:
            print("You're stranger!")
else:
    print("Unknown user.")


# Lists

a = 5 > 3       #true
b = 8 == 2*4     #true
c = len("Python") == 6  #true
d = 10 <= 5      #false
e = "Data"[1] == "D"    #false

a and b = True
a or d = True 
c = True
# True True
True

a = 10 > 11
b = 10 == 5 * 2

print(a, b)
print(a or b)
print(not a)

num = int(input("Write a number between 10 and 20: "))
if num > 10 and num < 20:
    print("Working")
else:
    print("not working")

fruits = ["apple", "banana", "cherry", "date", "elderberry"]
print(fruits[2])
print(fruits[-1])
print(fruits[-3])

fruits = ["apple", "banana", "cherry", "date", "elderberry"]
print(fruits[1:4])
print(fruits[-4:-1])
print(fruits[:3])
print(fruits[2:])

nested_list = [10, [20, 30, [40, 50]], 60]

print(nested_list[0])
print(nested_list[1])
print(nested_list[1][2])
print(nested_list[1][2][1])
print(nested_list[-1])
print(nested_list[1][-1][-2])


malist = ["banana", 10, 20, 30, "watermelon", 15]
print(malist[0])
print(malist[1])
print(malist[2])
print(malist[4])
malist[0] = "apple"
malist.remove("watermelon")
print(len(malist))


1
even = 0
odd = 0
for i in range(56):
    if i % 2 == 0:
        even = even + 1
    else:
        odd = odd + 1
print(f"even nums:{even}")
print(f"odd nums:{odd}")

2,3

for i in range(1, 11):
    for a in range(1, 11):
        print(f"{i} x {a} = {i * a}")


４_
for i in range(1, 101):
    if i % (3*5) == 0:
        print("FizzBuzz")
    elif i % 5 == 0:
        print("Buzz")
    elif i % 3 == 0:
        print("Fizz")
    else:
        print(i)

5
list = []
students = int(input("How many students are in the class?: "))
for i in range(students):
    score = int(input(f"Enter score for student{i + 1}: "))
    list.append(score)
print(f"average score: {sum(list) / len(list)}")
print(f"Highest score: {max(list)}")
print(f"Lowest score: {min(list)}")

total = 0 
while True:
    num = int(input("Enter a num: "))
    
    if num == 0:
        break
    total += num
print("total sum: ", total)