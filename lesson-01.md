## Overview of Python 

###### Lesson 1 

- Agenda Introduction Variables and Types Numerics and Booleans Strings and Slicing Lists 

- ıı Console I/O Control Flow Loops and range() 

- <mark>自</mark> 

Course Goals 

##### Course Goals 1. Develop skills with Python fundamentals 

##### Course Goals 

###### 1. Develop skills with Python fundamentals 2. Learn to recognize and write "good" Python 

##### Course Goals 

###### 1. Develop skills with Python fundamentals 2. Learn to recognize and write "good" Python 3. Gain experience with practical Python tasks 

##### Course Goals 

###### 1. Develop skills with Python fundamentals 2. Learn to recognize and write "good" Python 3. Gain experience with practical Python tasks 4. Understand when to choose Python (or not) 

History of Python 

##### History of Python 



Guido van Rossum Google, Dropbox, Microsoft _ 

##### History of Python 



Python 1:  1994 

Guido van Rossum Google, Dropbox, Microsoft _ 

##### History of Python 



Python 1:  1994 Python 2:  2000 

Guido van Rossum Google, Dropbox, Microsoft _ 

##### History of Python 



Python 1:  1994 Python 2:  2000 Python 3:  2008 

Guido van Rossum Google, Dropbox, Microsoft _ 

History of Python Python 1:  1994 Python 2:  2000 Python 3:  2008 Guido van Rossum Google, Dropbox, Microsoft<sup>一</sup> _ We are using Python >= 3.10.x 

Philosophy of Python 

##### Philosophy of Python 

###### The Zen of Python, by Tim Peters 

##### Philosophy of Python 

The Zen of Python, by Tim Peters Beautiful is better than ugly. 

##### Philosophy of Python 

The Zen of Python, by Tim Peters Beautiful is better than ugly. Explicit is better than implicit. 

##### Philosophy of Python 

The Zen of Python, by Tim Peters Beautiful is better than ugly. Explicit is better than implicit. Simple is better than complex. 

##### Philosophy of Python 

The Zen of Python, by Tim Peters Beautiful is better than ugly. Explicit is better than implicit. Simple is better than complex. Complex is better than complicated. 

##### Philosophy of Python 

The Zen of Python, by Tim Peters Beautiful is better than ugly. Explicit is better than implicit. Simple is better than complex. Complex is better than complicated. Flat is better than nested. 

##### Philosophy of Python 

The Zen of Python, by Tim Peters Beautiful is better than ugly. Explicit is better than implicit. Simple is better than complex. Complex is better than complicated. Flat is better than nested. Sparse is better than dense. 

##### Philosophy of Python 

The Zen of Python, by Tim Peters Beautiful is better than ugly. Explicit is better than implicit. Simple is better than complex. Complex is better than complicated. Flat is better than nested. Sparse is better than dense. Readability counts. 

##### “Hello World” in Java 

public class HelloWorld { public static void main(String[] args) { System.out.println("Hello World!"); } } 

##### “Hello World” in C++ 

#include <iostream> using namespace std; 

int main() { 

cout << "Hello World!" << endl; } 

“Hello World” in Python print("Hello world!") 

Who Uses Python? 

Python in Business yelp R Dropbox Eventbrite Quora venmo Google Insta You Tube Instagram 



# Other Python Users NASA EVE 

INDUSTRIAL LIGHT & MAGIC 

Let’s Get Started! 

~> 

##### Interactive Interpreter 

##### Interactive Interpreter 

~> python3 

##### Interactive Interpreter 

~> python3 Python 3.10.6 (main, May 29 2023, 11:10:38) [GCC 11.3.0] on linux Type "help", "copyright", "credits" or "license" for more information. >>> 

##### Interactive Interpreter 

~> python3 Python 3.10.6 (main, May 29 2023, 11:10:38) [GCC 11.3.0] on linux Type "help", "copyright", "credits" or "license" for more information. >>> 

You can write Python code right here! 

<mark>#</mark> 

> Pound Sign Hashtag Sharp <mark>#</mark> Number Sign Octothorpe 

Comments 

Comments # Single line comments start with a '#' 

Comments # Single line comments start with a '#' """ Multiline strings can be written using three "s, and are often used as function and module comments """ 

Variables 

Variables 

##### Variables 

###### x = 2 

###### No semicolon! 

##### Variables 

x = 2 x * 7 # => 14 

###### No semicolon! 

##### Variables 

x = 2 x * 7 # => 14 x = "Hello, I'm " 

###### No semicolon! 

##### Variables 

###### x = 2 x * 7 # => 14 

No semicolon! 

x = "Hello, I'm " x + "Python!" # => "Hello, I'm Python" 

##### Variables 

###### x = 2 x * 7 # => 14 

No semicolon! 

What happened here?! 

x = "Hello, I'm " x + "Python!" # => "Hello, I'm Python" 

Where’s My Type? In Java or C++ int x = 0; 

##### Where’s My Type? 

In Python 

### x = 0 

Where’s My Type? Variables in Python are **dynamically-typed** : declared without an explicit type However, **objects** have a type, so Python knows the type of a variable, even if you don't 

Where’s My Type? Variables in Python are **dynamically-typed** : declared without an explicit type However, **objects** have a type, so Python knows the type of a variable, even if you don't type(None)     # => <class 'NoneType'> 

Where’s My Type? Variables in Python are **dynamically-typed** : declared without an explicit type However, **objects** have a type, so Python knows the type of a variable, even if you don't type(1)        # => <class 'int'> This is the same object type("Hello")  # => <class 'str'> as the literal type int type(None)     # => <class 'NoneType'> 

This is the same object as the literal type int 

Where’s My Type? Variables in Python are **dynamically-typed** : declared without an explicit type However, **objects** have a type, so Python knows the type of a variable, even if you don't type(1)        # => <class 'int'> This is the same object type("Hello")  # => <class 'str'> as the literal type int type(None)     # => <class 'NoneType'> type(int)      # => <class 'type'> Python's dynamic type system type(type(int)) # => <class 'type'> 

This is the same object as the literal type int 

Numbers and Math 

Numbers and Math 

##### Numbers and Math 

3 # => 3   (int) 3.0 # => 3.0 (float) 

Python has two numeric types int and float 

##### Numbers and Math 

3 # => 3   (int) 3.0 # => 3.0 (float) 

Python has two numeric types int and float 

1 + 1 # => 2 8 - 1 # => 7 10 * 2 # => 20 9 / 3 # => 3.0 5 / 2 # => 2.5 7 / 1.4 # => 5.0 

##### Numbers and Math 

3 # => 3   (int) 3.0 # => 3.0 (float) 

Python has two numeric types int and float 

1 + 1 # => 2 8 - 1 # => 7 10 * 2 # => 20 9 / 3 # => 3.0 

- 5 / 2 # => 2.5 

7 / 1.4 # => 5.0 

7 // 3 # => 2  (integer division) 

7 % 3 # => 1  (integer modulus) 2 ** 4 # => 16 (exponentiation) 

Booleans 

##### Booleans 

True            # => True False           # => False 

bool is a subtype of int, where True == 1 and False == 0 

##### Booleans 

True            # => True False           # => False not True        # => False True and False  # => False True or False   # => True (short-circuits) 

bool is a subtype of int, where True == 1 and False == 0 

##### Booleans 

True            # => True False           # => False not True        # => False True and False  # => False True or False   # => True (short-circuits) 

bool is a subtype of int, where True == 1 and False == 0 

1 == 1 # => True 2 * 3 == 5 # => False 1 != 1 # => False 2 * 3 != 5 # => True 

##### Booleans 

True            # => True False           # => False not True        # => False True and False  # => False True or False   # => True (short-circuits) 

bool is a subtype of int, where True == 1 and False == 0 

1 == 1 # => True 2 * 3 == 5 # => False 1 != 1 # => False 2 * 3 != 5 # => True 

1 < 10 # => True 2 >= 0 # => True 1 < 2 < 3 # => True  (1 < 2 and 2 < 3) 1 < 2 >= 3 # => False (1 < 2 and 2 >= 3) 

Strings 

Strings 

##### Strings 

###### No char in Python! Both ' and " create string literals 

##### Strings 

No char in Python! Both ' and " create string literals 

greeting = 'Hello' group = "wørld" # Unicode by default 

##### Strings 

No char in Python! Both ' and " create string literals 

greeting = 'Hello' group = "wørld" # Unicode by default greeting + ' ' + group + '!' # => 'Hello wørld!' 

##### Indexing 

0 1 2 3 4 5 6 ' s='Arthur 

##### Indexing 

0 1 2 3 4 5 6 ' s='Arthur s[0] == 'A' s[1] == 'r' s[4] == 'u' s[6] # Bad! 

##### Negative Indexing 

0 1 2 3 4 5 6 ' s='Arthur -6  -5  -4 -3   -2   -1   0 

##### Negative Indexing 

0 1 2 3 4 5 6 ' s='Arthur -6  -5  -4 -3   -2   -1   0 s[-1] == 'r' s[-2] == 'u' s[-4] == 't' s[-6] == 'A' 

##### Slicing 

0 1 2 3 4 5 6 ' s='Arthur 

##### Slicing 

0 1 2 3 4 5 6 ' s='Arthur 



##### Slicing 

0 1 2 3 4 5 6 ' s='Arthur 



s[0:2] ==  'Ar' 

##### Slicing 

0 1 2 3 4 5 6 s='Arthur' s[0:2] ==  'Ar' 

##### Slicing 

0 1 2 3 4 5 6 s='Arthur' s[0:2] ==  'Ar' s[3:6] == 'hur' 

##### Slicing 

0 1 2 3 4 5 6 s='Arthur' s[0:2] ==  'Ar' s[3:6] == 'hur' s[1:4] == 'rth' 

##### Strings 

0 1 2 3 4 5 6 ' s='Arthur s[:2] ==  'Ar' Implicitly starts at 0 s[3:] == 'hur' Implicitly ends at the end 

Converting Values 

##### Converting Values 

str(42)       # => "42" 

##### Converting Values 

str(42)       # => "42" int("42")     # => 42 

##### Converting Values 

str(42)       # => "42" int("42")     # => 42 float("2.5")  # => 2.5 

##### Converting Values 

str(42)       # => "42" int("42")     # => 42 float("2.5")  # => 2.5 float("1")    # => 1.0 

Lists (first round) 

Lists easy_as = [1,2,3] 

##### Lists 

Square brackets delimit lists easy_as = [1,2,3] 

Lists Square brackets delimit lists easy_as = [1,2,3] 

Commas separate elements 

##### Lists 

[] 

Versatile Incredibly common ≈ ArrayList / Vector 

Basic Lists 

##### Basic Lists 

# Create a new list 

empty = [] letters = ['a', 'b', 'c', 'd'] numbers = [2, 3, 5] 

##### Basic Lists 

# Create a new list empty = [] letters = ['a', 'b', 'c', 'd'] numbers = [2, 3, 5] # Lists can contain elements of different types mixed = [4, 5, "seconds"] 

##### Basic Lists 

# Create a new list empty = [] letters = ['a', 'b', 'c', 'd'] numbers = [2, 3, 5] # Lists can contain elements of different types mixed = [4, 5, "seconds"] # Append elements to the end of a list numbers.append(7)   # numbers == [2, 3, 5, 7] numbers.append(11)  # numbers == [2, 3, 5, 7, 11] 

Inspecting List Elements 

Inspecting List Elements # Access elements at a particular index numbers[0]  # => 2 numbers[-1]  # => 11 

Inspecting List Elements # Access elements at a particular index numbers[0]  # => 2 numbers[-1]  # => 11 # You can also slice lists - the same rules apply letters[:3]  # => ['a', 'b', 'c'] numbers[1:-1]  # => [3, 5, 7] 

Nested Lists 

##### Nested Lists 

# Lists really can contain anything - even other lists! x = [letters, numbers] x  # => [['a', 'b', 'c', 'd'], [2, 3, 5, 7, 11]] 

Nested Lists # Lists really can contain anything - even other lists! x = [letters, numbers] 

x  # => [['a', 'b', 'c', 'd'], [2, 3, 5, 7, 11]] x[0]  # => ['a', 'b', 'c', 'd'] 

##### Nested Lists 

# Lists really can contain anything - even other lists! x = [letters, numbers] 

x  # => [['a', 'b', 'c', 'd'], [2, 3, 5, 7, 11]] x[0]  # => ['a', 'b', 'c', 'd'] x[0][1]  # => 'b' 

##### Nested Lists 

# Lists really can contain anything - even other lists! x = [letters, numbers] 

x  # => [['a', 'b', 'c', 'd'], [2, 3, 5, 7, 11]] x[0]  # => ['a', 'b', 'c', 'd'] x[0][1]  # => 'b' x[1][2:]  # => [5, 7, 11] 

General Queries 

##### General Queries 

# Length (len) len([])  # => 0 len("python")  # => 6 len([4,5,"seconds"])  # => 3 

##### General Queries 

# Length (len) len([])  # => 0 len("python")  # => 6 len([4,5,"seconds"])  # => 3 

# Membership (in) 0 in []  # => False 'y' in 'python' # => True 'minutes' in [4, 5, 'seconds']  # => False 

Console I/O 

Console I/O 

Console I/O # Read a string from the user >>> name = input("What is your name? ") 

input prompts the user for input 

##### Console I/O 

# Read a string from the user >>> name = input("What is your name? ") _What is your name?_ 

input prompts the user for input 

##### Console I/O 

# Read a string from the user >>> name = input("What is your name? ") _What is your name?_ Marc 

input prompts the user for input 

##### Console I/O 

input prompts the user for input 

# Read a string from the user >>> name = input("What is your name? ") _What is your name?_ Marc >>> print("I'm Python. Nice to meet you,", name) I'm Python. Nice to meet you, Marc 

Go to Lab 1 

Control Flow 

##### If Statements 

#### No parentheses if the_world_is_flat: print("Don't fall off!") 

Colon 

No curly braces! 

Use 4 spaces to indent 

##### 4 Spaces?! **Readability counts** Removes visually-cluttering punctuation **Editor Settings** 

{ "tab_size": 4, "translate_tabs_to_spaces": true, } 

##### If Statements 

if some_condition: print('Some condition holds') elif other_condition: print('Other condition holds') else: print('Neither condition holds') 

zero or more elifs 

else is optional 

An Aside Python has no _switch_ statement, opting for if/elif/else chains 

Truthy and Falsy 

##### Truthy and Falsy 

# 'Falsy' bool(None) bool(False) bool(0) bool(0.0) bool('') 

##### Truthy and Falsy 

# 'Falsy' bool(None) bool(False) bool(0) bool(0.0) bool('') 

# Empty data structures are 'falsy' bool([])  # => False 

##### Truthy and Falsy 

# 'Falsy' bool(None) bool(False) bool(0) bool(0.0) bool('') 

# Empty data structures are 'falsy' bool([])  # => False # Everything else is 'truthy' 

##### Truthy and Falsy 

# 'Falsy' bool(None) bool(False) bool(0) bool(0.0) bool('') 

# Empty data structures are 'falsy' bool([])  # => False 

# Everything else is 'truthy' 

# How should we check for an empty list? 

##### Truthy and Falsy 

# 'Falsy' bool(None) bool(False) bool(0) bool(0.0) bool('') 

# Empty data structures are 'falsy' bool([])  # => False 

# Everything else is 'truthy' 

# How should we check for an empty list? data = [] if data: process(data): else: print("There's no data!") 

##### Truthy and Falsy 

# 'Falsy' bool(None) bool(False) bool(0) bool(0.0) bool('') 

# Empty data structures are 'falsy' bool([])  # => False 

# Everything else is 'truthy' 

# How should we check for an empty list? data = [] if data: process(data): else: print("There's no data!") 

You should almost never test if expr == True 

Go to Lab 2 

Loops 

##### For Loops 

#### Loop explicitly over data for item in iterable: process(item) 

Strings, lists, etc. 

No loop counter! 

###### range 

Used to iterate over a sequence of numbers 

###### range 

range(3) # generates 0, 1, 2 

Used to iterate over a sequence of numbers 

###### range 

range(3) # generates 0, 1, 2 

range(5, 10) # generates 5, 6, 7, 8, 9 

Used to iterate over a sequence of numbers 

###### range 

range(3) # generates 0, 1, 2 

range(5, 10) # generates 5, 6, 7, 8, 9 

Used to iterate over a sequence of numbers 

range(2, 12, 3) # generates 2, 5, 8, 11 

###### range 

range(3) # generates 0, 1, 2 

range(5, 10) # generates 5, 6, 7, 8, 9 

Used to iterate over a sequence of numbers 

range(2, 12, 3) # generates 2, 5, 8, 11 

range(-7, -30, -5) # generates -7, -12, -17, -22, -27 

###### range 

range(3) # generates 0, 1, 2 

range(5, 10) # generates 5, 6, 7, 8, 9 

Used to iterate over a sequence of numbers 

range(2, 12, 3) # generates 2, 5, 8, 11 

range(-7, -30, -5) # generates -7, -12, -17, -22, -27 range(stop) or range(start, stop[, step]) 

break and continue 

###### break and continue 

for n in range(10): if n == 6: break print(n, end=',') # => 0, 1, 2, 3, 4, 5, 

###### break and continue 

for n in range(10): if n == 6: break print(n, end=',') # => 0, 1, 2, 3, 4, 5, 

break breaks out of the smallest enclosing for or while loop 

###### break and continue 

for n in range(10): if n == 6: break print(n, end=',') # => 0, 1, 2, 3, 4, 5, for n in range(10): if n % 2 == 0: print("Even", n) continue print("Odd", n) 

break breaks out of the smallest enclosing for or while loop 

###### break and continue 

for n in range(10): if n == 6: break print(n, end=',') # => 0, 1, 2, 3, 4, 5, 

break breaks out of the smallest enclosing for or while loop 

for n in range(10): if n % 2 == 0: print("Even", n) continue print("Odd", n) 

continue continues with the next iteration of the loop 

Go to Lab 3 

Functions, first round 

##### Writing Functions 

#### The def keyword defines a function Parameters have no explicit types def fn_name(param1, param2): value = do_something() return value 

Parameters have no explicit types 

return is optional 

if either return or its value are omitted, implicitly returns None 

## Prime Number Generator 

Prime Number Generator 

##### Prime Number Generator 

###### def is_prime(n): 

##### Prime Number Generator 

def is_prime(n): for i in range(2, n): 

##### Prime Number Generator 

def is_prime(n): for i in range(2, n): if n % i == 0: 

##### Prime Number Generator 

def is_prime(n): for i in range(2, n): if n % i == 0: return False 

##### Prime Number Generator 

def is_prime(n): for i in range(2, n): if n % i == 0: return False return True 

##### Prime Number Generator 

def is_prime(n): for i in range(2, n): if n % i == 0: return False return True 

n = input("Enter a number: ") 

##### Prime Number Generator 

def is_prime(n): for i in range(2, n): if n % i == 0: return False return True 

n = input("Enter a number: ") for x in range(2, int(n)): 

##### Prime Number Generator 

def is_prime(n): for i in range(2, n): if n % i == 0: return False return True 

n = input("Enter a number: ") for x in range(2, int(n)): if is_prime(x): print(x, " is prime") else: print(x, " is not prime") 

