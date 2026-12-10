# lab 4, exercise 10

primes = [2]
current = 3

maxi = int(input("How many prime numbers? "))

while len(primes) < maxi:
    isprime = True
    for p in primes:
        if current % p == 0:
            isprime = False
            break
    if isprime:
        primes.append(current)
    current += 2

print(primes)
