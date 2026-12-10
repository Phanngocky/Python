# lab 7 - exercise 1

def sum(n):
    s = 0
    for i in range(1,n+1):
        s += i
    return s

def fact1(n):
    f = 1
    for i in range(2,n+1):
        f *= i
    return f

def fact2(n):
    if n < 2:
        return 1
    return n * fact2(n-1)

def fib1(n):
    if n < 2:
        return n
    f_1, f_2 = 1, 1
    for i in range(3,n+1):
        t = f_1
        f_1 = f_2
        f_2 = f_2 + t
    return f_2

def fib_list(n):
    r = [1, 1]
    if n < 2:
        return n
    f_1, f_2 = 1, 1
    for i in range(3,n+1):
        t = f_1
        f_1 = f_2
        f_2 = f_2 + t
        r.append(f_2)
    return r

def fib2(n):
    if n < 3:
        return 1
    return fib2(n-1) + fib2(n-2)

def expo1(rank = 6):
    e = 1
    for n in range(1,rank+1):
        e += 1/fact1(n)
    return e

def expo2(rank = 6):
    e, f = 1, 1
    for n in range(1,rank + 1):
        e += 1/f
        f *= n + 1
    return e

