# lab 2 - exercise 3

# driver licence

name = input("your name? ")
age  = int(input("how old are you? "))

if age < 18:
    print("Sorry " + name + ", you must be over 18 to drive a car")
else:
    licence = input("have you got your driver licence (answer 'y' or 'n')? ")
    if licence == "y":
        print("Ok " + name + ", have a good trip!")
    elif licence == 'n':
        print("Sorry " + name + ", you must hold a driver licence to drive a car")
    else:
        print("Sorry, I didn't understand your answer")
