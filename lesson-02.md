# Python Fundamentals 

##### Lesson 2 

### Agenda 



Objects & Types Redux String Formatting File I/O Scripts, Modules, Imports 

Objects and Types Redux 

Objects 

Everything is an Object 

### Everything is an Object 

###### isinstance(4, object)        # => True 

### Everything is an Object 

isinstance(4, object)        # => True isinstance("Hello", object)  # => True 

### Everything is an Object 

isinstance(4, object)        # => True isinstance("Hello", object)  # => True isinstance(None, object)     # => True 

### Everything is an Object 

isinstance(4, object)        # => True isinstance("Hello", object)  # => True isinstance(None, object)     # => True isinstance([1,2,3], object)  # => True 

Objects have Identity 

### Objects have Identity id(object) gives object's "identity" 

Objects have Identity id(object) gives object's "identity" "Identity" is unique, fixed during an object's lifetime 

Objects have Identity id(object) gives object's "identity" "Identity" is unique, fixed during an object's lifetime Objects are tagged with their type at runtime 

Objects have Identity id(object) gives object's "identity" "Identity" is unique, fixed during an object's lifetime Objects are tagged with their type at runtime Objects contain pointers to their data blob 

Objects have Identity id(object) gives object's "identity" "Identity" is unique, fixed during an object's lifetime Objects are tagged with their type at runtime Objects contain pointers to their data blob This means even small things take up a lot of space! 

Objects have Identity id(object) gives object's "identity" "Identity" is unique, fixed during an object's lifetime Objects are tagged with their type at runtime Objects contain pointers to their data blob This means even small things take up a lot of space! (4).__sizeof__() # => 28 (bytes) 

Objects have Identity id(object) gives object's "identity" "Identity" is unique, fixed during an object's lifetime Objects are tagged with their type at runtime Objects contain pointers to their data blob This means even small things take up a lot of space! 

(4).__sizeof__() In CPython (reference implementation in C), # => 28 (bytes) id gives the PyObject's memory address 

An Analogy 

### An Analogy 

Imagine a Python object as a suitcase. They come in different sizes and store different values. 

Each suitcase has a given type, and holds some value 

### An Analogy 

Imagine a Python object as a suitcase. _int_ They come in different sizes and store different 47,320 values. Each suitcase has a given type, and holds some value 

### An Analogy 

Imagine a Python object as a suitcase. _int_ They come in different sizes and store different 47,320 values. Each suitcase has a given type, and holds some value Python handles all of your baggage (objects) for you! 

### An Analogy 



<!-- Start of picture text -->
int<br>47,320<br>string<br>"Hello"<br><!-- End of picture text -->

Imagine a Python object as a suitcase. They come in different sizes and store different values. Each suitcase has a given type, and holds some value 

Python handles all of your baggage (objects) for you! 

Variables 

Variables 

### Variables Variables are references to objects 

Variables Variables are references to objects Little more than a pointer 

### Variables Variables are references to objects Little more than a pointer 



<!-- Start of picture text -->
int<br>47,320<br><!-- End of picture text -->

### Variables Variables are references to objects Little more than a pointer 



<!-- Start of picture text -->
x = 47320<br><!-- End of picture text -->



<!-- Start of picture text -->
int<br>47,320<br><!-- End of picture text -->

### Variables Variables are references to objects Little more than a pointer 

###### In our analogy, a variable is a label for your baggage 



<!-- Start of picture text -->
x = 47320<br><!-- End of picture text -->



<!-- Start of picture text -->
int<br>47,320<br><!-- End of picture text -->

### Variables Variables are references to objects Little more than a pointer 

###### In our analogy, a variable is a label for your baggage 



<!-- Start of picture text -->
x = 47320<br><!-- End of picture text -->



<!-- Start of picture text -->
x<br>int<br>47,320<br><!-- End of picture text -->

Symbol Table 

Symbol Table Namespaces are one honking great idea! 

Symbol Table Namespaces are one honking great idea! A namespace maintains information about labels 

Symbol Table Namespaces are one honking great idea! A namespace maintains information about labels Local namespace access via locals() 



<!-- Start of picture text -->
Symbol Table<br>Namespaces are one honking great idea!<br>A namespace maintains information about labels<br>Local namespace access via  locals()<br>int<br>47,320<br>x<br>x = 47320<br><!-- End of picture text -->



<!-- Start of picture text -->
Symbol Table<br>Namespaces are one honking great idea!<br>A namespace maintains information about labels<br>Local namespace access via  locals()<br>int<br>47,320<br>x<br>x = 47320<br>str<br>y<br>y = "Hello!"<br>‘Hello!’<br><!-- End of picture text -->



<!-- Start of picture text -->
Symbol Table<br>Namespaces are one honking great idea!<br>A namespace maintains information about labels<br>Local namespace access via  locals()<br>int<br>47,320<br>x<br>x = 47320<br>str<br>y<br>y = "Hello!"<br>‘Hello!’<br>Symbol table<br><!-- End of picture text -->

Variable Assignment 

Variable Assignment Assigning from a variable does **not** copy an object. 

Variable Assignment Assigning from a variable does **not** copy an object. Instead, it adds another reference to the same object. 

Variable Assignment Assigning from a variable does **not** copy an object. Instead, it adds another reference to the same object. Python will **always** handle the creation of new objects. 



<!-- Start of picture text -->
Variable Assignment<br>Assigning from a variable does  not  copy an object.<br>Instead, it adds another reference to the same object.<br>Python will  always  handle the creation of new objects.<br>x<br>x = 47320<br>int<br>47,320<br><!-- End of picture text -->



<!-- Start of picture text -->
Variable Assignment<br>Assigning from a variable does  not  copy an object.<br>Instead, it adds another reference to the same object.<br>Python will  always  handle the creation of new objects.<br>x<br>x = 47320<br>int<br>47,320<br>y = x<br><!-- End of picture text -->



<!-- Start of picture text -->
Variable Assignment<br>Assigning from a variable does  not  copy an object.<br>Instead, it adds another reference to the same object.<br>Python will  always  handle the creation of new objects.<br>x<br>x = 47320<br>int<br>47,320<br>y = x y<br><!-- End of picture text -->

Duck Typing 

When I see a bird that walks like a duck and swims like a duck and quacks like a duck, I call that bird a duck. 

James Whitcomb Riley 

Duck Typing 

### Duck Typing 

def compute(a, b, c): return (a + b) * c 

### Duck Typing 

def compute(a, b, c): return (a + b) * c compute(1, 2, 3)  # => 9 

### Duck Typing 

def compute(a, b, c): return (a + b) * c compute(1, 2, 3)  # => 9 compute([1], [2, 3], 2) # => [1, 2, 3, 1, 2, 3] 

### Duck Typing 

def compute(a, b, c): return (a + b) * c compute(1, 2, 3)  # => 9 compute([1], [2, 3], 2) # => [1, 2, 3, 1, 2, 3] compute('l', 'olo', 4)  # => 'lolololololololo' 

### Duck Typing 

def compute(a, b, c): return (a + b) * c compute(1, 2, 3)  # => 9 compute([1], [2, 3], 2) # => [1, 2, 3, 1, 2, 3] compute('l', 'olo', 4)  # => 'lolololololololo' For compute, all that matters is that the arguments support + and * 

Duck Typing 

Duck Typing If you can walk, swim, and quack, then you're a Duck 

Duck Typing If you can walk, swim, and quack, then you're a Duck Promotes interface-style generic programming 

Duck Typing If you can walk, swim, and quack, then you're a Duck Promotes interface-style generic programming We'll see more later - stay tuned! 

Aside: is vs. == 

is vs == 

#### is vs == We've seen == for equality testing 

1 == 1.0 



<!-- Start of picture text -->
True!<br><!-- End of picture text -->

is vs == We've seen == for equality testing 1 == 1.0 but we know these are fundamentally different type(1) != type(1.0) int != float 

True! 

is vs == We've seen == for equality testing True! 1 == 1.0 but we know these are fundamentally different a is not b type(1) != type(1.0) int != is syntactic sugar for float not (a is b) The is operator checks _identity_ instead of _equality_ 

is vs == We've seen == for equality testing 1 == 1.0 but we know these are fundamentally different a is not b type(1) != type(1.0) int != is syntactic sugar for float not (a is b) When comparing against None or other singletons, always use is None instead of == None 

True! 

a is not b is syntactic sugar for not (a is b) 

## Analogy **is** checks if the suitcases are the same **==** checks if they have the same content 

## is vs == Almost always! Use == when comparing values Use is when comparing identities 

Almost never! 

String Redux 

Special Characters 

### Special Characters 

print('doesn\'t')  # => doesn't print("doesn't")   # => doesn't 

### Special Characters 

print('doesn\'t')  # => doesn't print("doesn't")   # => doesn't print('"Yes," he said.')    # => "Yes," he said. print("\"Yes,\" he said.")  # => "Yes," he said. 

Special Characters print('doesn\'t')  # => doesn't print("doesn't")   # => doesn't 

print('"Yes," he said.')    # => "Yes," he said. print("\"Yes,\" he said.")  # => "Yes," he said. print('"Isn\'t," she said.')  # => "Isn't," she said. 

Special Characters print('doesn\'t')  # => doesn't print("doesn't")   # => doesn't print('"Yes," he said.')    # => "Yes," he said. print("\"Yes,\" he said.")  # => "Yes," he said. print('"Isn\'t," she said.')  # => "Isn't," she said. 

Choose the easiest string delimiter to work with! 

Useful String Methods 

### Useful String Methods greeting = "Hello world! " 

### Useful String Methods 

greeting = "Hello world! " greeting[4]          # => 'o' 'world' in greeting  # => True len(greeting)        # => 13 

### Useful String Methods 

greeting = "Hello world! " greeting[4]          # => 'o' 'world' in greeting  # => True len(greeting)        # => 13 greeting.find('lo')          # => 3 (-1 if not found) greeting.replace('llo', 'y') # => "hey world!" greeting.startswith('hell')  # => True greeting.isalpha()           # => False (due to '!') 

Useful String Methods 

### Useful String Methods greeting = "Hello world! " 

### Useful String Methods 

greeting = "Hello world! " greeting.lower()  # => "hello world! " greeting.title()  # => "Hello World! " 

### Useful String Methods 

greeting = "Hello world! " greeting.lower()  # => "hello world! " greeting.title()  # => "Hello World! " greeting.strip()  # => "Hello world!" greeting.strip('! ')  # => "Hello world" (no '!') 

Strings <—> Lists 

### Strings <—> Lists # `split` partitions a string by a delimiter 

Strings <—> Lists # `split` partitions a string by a delimiter 'ham cheese bacon'.split() # => ['ham', 'cheese', 'bacon'] 

### Strings <—> Lists 

# `split` partitions a string by a delimiter 'ham cheese bacon'.split() # => ['ham', 'cheese', 'bacon'] '03-30-2016'.split(sep='-') # => ['03', '30', '2016'] 

### Strings <—> Lists 

# `split` partitions a string by a delimiter 'ham cheese bacon'.split() # => ['ham', 'cheese', 'bacon'] '03-30-2016'.split(sep='-') # => ['03', '30', '2016'] 

# `join` creates a string from a list 

Strings <—> Lists # `split` partitions a string by a delimiter 'ham cheese bacon'.split() # => ['ham', 'cheese', 'bacon'] '03-30-2016'.split(sep='-') # => ['03', '30', '2016'] 

# `join` creates a string from a list ', '.join(['Eric', 'John', 'Michael']) # => "Eric, John, Michael" 

String Formatting 

String Formatting # Curly braces in strings are placeholders '{} {}'.format('monty', 'python')  # => 'monty python' 

String Formatting # Curly braces in strings are placeholders '{} {}'.format('monty', 'python')  # => 'monty python' # Provide values by position or by placeholder "{0} can be {1} {0}s".format("strings", "formatted") "{name} loves {food}".format(name="Marc", food="cherries") 

String Formatting # Curly braces in strings are placeholders '{} {}'.format('monty', 'python')  # => 'monty python' # Provide values by position or by placeholder "{0} can be {1} {0}s".format("strings", "formatted") "{name} loves {food}".format(name="Sam", food="plums") # Pro: Values are converted to strings "{} squared is {}".format(5, 5 ** 2) 

Fancier Formatting 

Fancier Formatting # You can use C-style specifiers too! "{:06.2f}".format(3.14159)  # => 003.14 

Fancier Formatting # You can use C-style specifiers too! "{:06.2f}".format(3.14159)  # => 003.14 

# Padding is just another specifier '{:10}'.format('hi')  # => 'hi        ' '{:^12}'.format('TEST')  # => '****TEST****' 

Fancier Formatting # You can use C-style specifiers too! "{:06.2f}".format(3.14159)  # => 003.14 # Padding is just another specifier '{:10}'.format('hi')  # => 'hi        ' '{:^12}'.format('TEST')  # => '****TEST****' # You can even look up values! captains = ['Kirk', 'Picard'] "{caps[0]} > {caps[1]}".format(caps=captains) 

Fancier Formatting # You can use C-style specifiers too! "{:06.2f}".format(3.14159)  # => 003.14 # Padding is just another specifier '{:10}'.format('hi')  # => 'hi        ' '{:^12}'.format('TEST')  # => '****TEST****' # You can even look up values! captains = ['Kirk', 'Picard'] "{caps[0]} > {caps[1]}".format(caps=captains) 

More techniques online! 

Go to lab 4 

File I/O 

### File I/O 

## File Object (f) 

## Python Data 

###### f = open(filename, mode) 

File Object (f) 

### File I/O 

## Python Data 

f = open(filename, mode) 

Relative or Absolute File Object (f) 

### File I/O 

## Python Data 

f = open(filename, mode) Relative or r  read Absolute w write b binary 

## File Object (f) 

### File I/O 

## Python Data 

f = open(filename, mode) 

Relative or r  read Absolute w write b binary File Object (f) 

### File I/O 

## Python Data 

f = open(filename, mode) 

### File I/O 

Relative or r  read Absolute w write b binary 

## File Object (f) 

## Python Data 

f.close() 

### File I/O 



<!-- Start of picture text -->
f = open(filename, mode)<br>f.read(size)<br>Relative or<br>r  read<br>f.readline()<br>Absolute<br>w write   f.readlines()<br>  for line in f:<br>b binary<br>Read<br><!-- End of picture text -->

File Object (f) 

## Python Data 

f.close() 

### File I/O 

f = open(filename, mode) f.read(size) Relative or r  read f.readline() Absolute w write f.readlines() for line in f: b binary Read File Object (f) Write f.close() f.write(string) f.writelines(data) f.flush() 



## Python Data 

### What if…? 

f = open('file.txt', 'r') print(1 / 0)  # Crash! f.close() 

### What if…? 

f = open('file.txt', 'r') print(1 / 0)  # Crash! f.close() 

The file is never closed! 

The with expression 

### The with expression 

with open('file.txt', 'r') as f: content = f.read() print(1/0) 

### The with expression 

with open('file.txt', 'r') as f: content = f.read() print(1/0) 

The with expr as var construct ensures that expr will be entered and exited regardless of the code block execution 

### The with expression 

with open('file.txt', 'r') as f: content = f.read() print(1/0) 

The with expr as var construct ensures that expr will be entered and exited regardless of the code block execution 

f.closed  # => True 

### The with expression 

with open('file.txt', 'r') as f: content = f.read() print(1/0) 

The with expr as var construct ensures that expr will be entered and exited regardless of the code block execution 

f.closed  # => True 

""" `content` is still in scope """ 'content' in locals()  # => True 

Line-based text file reading with open('file.txt', 'r') as f: for line in f: print(line)  # process line 

Line-based text file reading with open('file.txt', 'r') as f: for line in f: print(line)  # process line line contains each line (a string) of the file one line at a time from top to bottom lines 

Line-based text file reading with open('file.txt', 'r') as f: for line in f: print(line)  # process line line contains each line (a string) of the file one line at a time from top to bottom lines 

with open('file.txt', 'r') as f: for line in f: line = line.strip()  # clean-up! print(line)  # process line 

Line-based text file reading with open('file.txt', 'r') as f: for line in f: print(line)  # process line line contains each line (a string) of the file one line at a time from top to bottom lines with open('file.txt', 'r') as f: for line in f: line = line.strip()  # clean-up! print(line)  # process line strip removes leading and trailing white spaces 

Line-based text file reading with open('file.txt', 'r') as f: while True: line = f.readline() if  not line: break print(line)  # process line 

Line-based text file reading with open('file.txt', 'r') as f: line contains each line (a string) of the file while True: line = f.readline() one line at a time if  not line: from top to bottom lines break print(line)  # process line 

Line-based text file reading with open('file.txt', 'r') as f: line contains each line (a string) of the file while True: line = f.readline() one line at a time if  not line: from top to bottom lines break print(line)  # process line 

line = f.readline()   # process line with open('file.txt', 'r') as f: while True: line = f.readline() if  not line: break print(line)  # process line 

Line-based text file reading with open('file.txt', 'r') as f: line contains each line (a string) of the file while True: line = f.readline() one line at a time if  not line: from top to bottom lines break print(line)  # process line line = f.readline()   # process line with open('file.txt', 'r') as f: while True: allows to process some lines line = f.readline() outside of the loop if  not line: break print(line)  # process line 

Go to lab 5 

Scripts, Modules, Imports 

### Recall: Interactive Interpreter 

~> python3 Python 3.10.6 (main, May 29 2023, 11:10:38) [GCC 11.3.0] on linux Type "help", "copyright", "credits" or "license" for more information. >>> 

You can write Python code right here! 

Interactive Interpreter 

### Interactive Interpreter 

## **Problem** Temporary 

## Interactive Interpreter **Problem** Temporary **Solution** Write code in a file! 

Python Script 

### Python Script 

#!/usr/bin/env python3 -tt """ File: hello.py """ 

On linux Shebang line specifies default executable and options 

_hello.py_ 

### Python Script 

#!/usr/bin/env python3 -tt """ File: hello.py """ def greet(name): print("Hey {}, I'm Python!".format(name)) 

On linux Shebang line specifies default executable and options 

_hello.py_ 

### Python Script 

#!/usr/bin/env python3 -tt """ File: hello.py """ def greet(name): print("Hey {}, I'm Python!".format(name)) 

On linux Shebang line specifies default executable and options 

# Run only if called as a script if __name__ == '__main__': name = input("What is your name? ") greet(name) The special __name__ variable is set to '__main__' if your file is executed as a script 

_hello.py_ 

### Running Python Scripts 

We supply the filename of the Python script to run after the python3 command 

Running Python Scripts ~> python3 filename.py We supply the filename of the Python script to run after the python3 command 

Running Python Scripts ~> python3 filename.py We supply the filename of the Python script to run after <output from the file> the python3 command 

### Running Python Scripts 

~> python3 filename.py We supply the filename of the Python script to run after <output from the file> the python3 command 

~> python3 hello.py 

### Running Python Scripts 

~> python3 filename.py We supply the filename of the Python script to run after <output from the file> the python3 command ~> python3 hello.py _What is your name?_ Marc 

### Running Python Scripts 

~> python3 filename.py We supply the filename of the Python script to run after <output from the file> the python3 command 

~> python3 hello.py _What is your name?_ Marc Hey Marc, I'm Python! 

~> 

Python Scripts Supplying the -i option (for 'interactive') will enter the interactive interpreter after running the python script 

Python Scripts ~> python3 -i filename.py Supplying the -i option (for 'interactive') will enter the interactive interpreter <output from the file> >>> after running the python script 

Python Scripts ~> python3 -i filename.py Supplying the -i option (for 'interactive') will enter the interactive interpreter <output from the file> >>> after running the python script 

>>> 

Now we have access to symbols from our script. Great for debugging! 

Interactive Scripts 

### Interactive Scripts 

###### ~> python3 -i hello.py 

### Interactive Scripts 

~> python3 -i hello.py _What is your name?_ Marc Hey Marc, I'm Python! 

### Interactive Scripts 

~> python3 -i hello.py _What is your name?_ Marc Hey Marc, I'm Python! >>> greet("Arthur") Hey Arthur, I'm Python! >>> 

Executable Scripts 

### Executable Scripts 

###### ~> chmod +x hello.py 

### Executable Scripts 

###### ~> chmod +x hello.py 

~> ./hello.py 

### Executable Scripts 

###### ~> chmod +x hello.py 

~> ./hello.py _What is your name?_ Marc 

### Executable Scripts 

###### ~> chmod +x hello.py 

~> ./hello.py _What is your name?_ Marc Hey Marc, I'm Python! 

~> 

Imports 

Using Modules 

### Using Modules 

# Import a module import math math.sqrt(16)  # => 4 

### Using Modules 

# Import a module import math math.sqrt(16)  # => 4 # Import specific symbols from a module into the local namespace from math import ceil, floor ceil(3.7)  # => 4.0 floor(3.7)   # => 3.0 

### Using Modules 

# Import a module import math math.sqrt(16)  # => 4 # Import specific symbols from a module into the local namespace from math import ceil, floor ceil(3.7)  # => 4.0 floor(3.7)   # => 3.0 # Bind module symbols to a new symbol in the local namespace from some_module import super_long_symbol_name as short_name 

### Using Modules 

# Import a module import math math.sqrt(16)  # => 4 # Import specific symbols from a module into the local namespace from math import ceil, floor ceil(3.7)  # => 4.0 floor(3.7)   # => 3.0 # Bind module symbols to a new symbol in the local namespace from some_module import super_long_symbol_name as short_name # Any python file (including those you write) is a module from my_script import my_function, my_variable 

