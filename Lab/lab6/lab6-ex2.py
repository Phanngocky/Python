# lab 6 - exercise 2

month = [ "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December" ]

temperature = [ float(input("enter temperature for " + m + ": ")) for m in month ]

average = sum(temperature)/len(temperature)

print("\nthe minimum temperature is", str(min(temperature)) + "°C")
print("the maximum temperature is", str(max(temperature)) + "°C")
print("the average is",round(average,2))

print("\nthe months the temperature was above average are:")
for t, m in zip(temperature,month):
    if t > average:
        print(m,"(" + str(t) + "°C)")
