# if-else code
# age = 5
# if age > 18:
#     print("old person")
# else:
#     print("baby")

# Ternary Operation

# age = 5
# print("old person" if age >= 18 else "baby")


#Amusement Park
#height over 120cm

# height = int(input("What is your height?: "))
# cost = 0
# if height >= 120:
#     print("You can take the ride.")
#    
#     age = int(input("What is your age?:"))
#     if age >= 18:
#         print("12$")
#         cost = 12
#     else:
#         print("5$")
#         cost = 5
#     picture = input("Do you want a picture? y for Yes and n for No: ")
#    
#     if picture == "y":
#         cost = cost + 3
#     print(f"the final cost is:{cost}")
# else:
#     print("no, you can't take the ride.")



# Python pizza


# size = input("Whar size do you want? s,m or l: ")
# pepperoni = input("y or n?: ")
# cheese = input("y or no?: ")

# if size == "y":
#     cost = 15
#     print("15$")
    
#     if pepperoni =="y":
#         cost = cost + 2
#         print("3$ extra")
# elif size == "m":
#     cost = 20
#     print("20$")
    
#     if pepperoni == "y":
#         cost = cost + 3
# elif size == "l":
#     cost = 25
#     print("25$")
#     if pepperoni == "y":
#         cost = cost + 3
#         print("+3$ extra")
# if cheese == "y":
#     cost = cost + 1
#     print("Extra cheese will be +1$")
# print(f"The total cost is: {cost}")

#AND                                                Truth_tables!
# pizza_hot = True
# pizza_has_cheese = True
# if pizza_hot and pizza_has_cheese:
#     print("Yum! i'll eat the pizza")
# else:
#     print("No thanks")



# #or
# is_morning = False
# is_sleepy = True
# if is_morning or is_sleepy:
#     print("time for coffee")
# else:
#     print("no coffee needed")a1





#not
# is_warm = False
# if not is_warm:
#     print("too cold! NO swimming")
# else:
#     print("perfect")


#combination of everything
# is_raining = True
# have_umbrella = False
# is_warm = True

# if (not is_raining and is_warm) or have_umbrella:
#     print("i'll go walk")
# else:
#     print("Staying inside")



# school_tomorrow = True
# is_saturday = False
# if (not school_tomorrow or is_saturday):
#     print("i'll go")
# else:
#     print("nvm")
# /if school_tomorrow == True or is_saturday == True:/


# And = (1)    or = (0.5),(0,5)



# sunny = True
# tired = False

# if sunny and tired:
#     print("i'll go jogging ")
# else:
#     print("i don't")

# my_friend = False
# exam = False
# has_invitation = False

# if (my_friend or exam) or not has_invitation:
#     print("i'll go")
# else:
#     print("nvm")





print(''' 
                                               /\      /\
                                               ||______||
                                               || ^  ^ ||
                                               \| |  | |/
                                                |______|
              __                                |  __  |
             /  \       ________________________|_/  \_|__
            / ^^ \     /=========================/ ^^ \===|
           /  []  \   /=========================/  []  \==|
          /________\ /=========================/________\=|
       *  |        |/==========================|        |=|
      *** | ^^  ^^ |---------------------------| ^^  ^^ |--
     *****| []  [] |           Death H         | []  [] | |
    *******        |          /_____\          |      * | |
   *********^^  ^^ |  ^^  ^^  |  |  |  ^^  ^^  |     ***| |
  ***********]  [] |  []  []  |  |  |  []  []  | ===***** |
 *************     |         @|__|__|@         |/ |*******|
***************   ***********--=====--**********| *********
***************___*********** |=====| **********|***********
 *************     ********* /=======\ ******** | *********
      ''')
a = input("Welcome to the House of death! You should choose one of two rooms. Good luck.if you choose wrong room, you will be death. Now choose one. Right or left: ")
if a == "Left":
    b = input("Well done! you just skipped the room where psychopath killers are. Now choose: Right or left: ")
    if b == "Right":
        c = input("good job! you survived this moment too! unbelievable. Now choose the last door! Right or Left?")
        if c == "Left":
            print("You won! Congratulation!! Be careful next time my dear FRIEND!:)")
        else:
            print("I feel bad for you. You're Dead")
    else:
        print("You're Dead")
else:
    print("You're dead")

# elif a == "Right":
#     input("You're so lucky, There was a lot of mad dogs. Now last choice to make you die. Right or left: ")
# elif a == "Right":
#     print("You skipped my House of death!!!")
# else:
#     print("You're dead")


