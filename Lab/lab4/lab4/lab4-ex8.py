# lab 4, exercise 8


even = []
odd  = []

user = input("Enter numbers separated by exactly one space: ").strip().split()

for n in user:
    n = int(n)
    if n % 2 == 0:
        even.append(n)
    else:
        odd.append(n)

print("The even numbers you entered:",even)
print("The odd numbers you entered:",odd)
