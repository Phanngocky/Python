# lab 2 - exercise 5

# computing the Body Mass Index (BMI)

height = float(input("enter your height (in meters): "))
weight = float(input("enter your weight (in kilograms): "))

bmi = weight / height ** 2;

print("your BMI is","{0:0.2f}".format(bmi))
print("your category is:", end=" ")

if bmi <= 15:
    print("very severely underweight")
elif bmi <= 16:
    print("severely underweight")
elif bmi <= 18.5:
    print("underweight")
elif bmi <= 25:
    print("normal")
elif bmi <= 30:
    print("overweight")
elif bmi <= 35:
    print("moderately obese")
elif bmi <= 40:
    print("severely obese")
else:
    print("very severely obese")
