# lab 4 - exercise 3

# temperature converter

raw = input("enter your temperature: ")
s = raw.split("°")
temp = float(s[0])
scale = s[1]

if scale == "F":
    t = (temp - 32)*5/9
    print(raw, "=", "{0:0.2f}°C".format(t))
elif scale == "C":
    print(raw, "=", "{0:0.2f}°F".format(9*temp/5 + 32))
else:
    print("unknown scale")
