Lab 1

Exercise 1

Write a Python program which reads two integer values ​​​​and prints the sum, difference, product, quotient, exact quotient and remainder. These are sample logs of the execution of the program (user input is in **bold** and underlined ):

```
x ?   7

y?   3
 7 + 3 = 10
7 - 3 = 4
7 x 3 = 21
7 / 3 = 2.3333333333333335
7 // 3 = 2
7 % 3 = 1

x ?   31
y ?   17
31 + 17 = 48
31 - 17 = 14
31 x 17 = 527
31 / 17 = 1.8235294117647058
31 // 17 = 1
31 % 17 = 14
```

Useful [functions](https://lms1.ute.udn.vn/mod/resource/view.php?id=20469): input, int, print, arithmetic operators

Exercise 2

Write a Python program to convert a temperature in degree _Celsius_ to the same temperature in degree _Fahrenheit,_ using the formula F = 9/5 C + 32 where F is the temperature in Fahrenheit and C the temperature in _Celsius._ These are sample logs of the execution of the program (user input is in **bold** and underlined ):  
<br/>

```
temperature in Celsius:   21.7

the temperature in Fahrenheit: 71.1
the temperature in Celsius:   -15
 the temperature in Fahrenheit: 5.0
the temperature in Celsius:   0
 the temperature in Fahrenheit: 32.0
```

Useful [functions](https://lms1.ute.udn.vn/mod/resource/view.php?id=20469): input, float, print, round

Exercise 3

Write a Python program to compute the bill from a restaurant. To compute the final bill, the program asks the user for three values ​​​​(all float values):  
<br/>

- the subtotal: the value for the meal
- the tax: to apply on the subtotal
- the tip: to apply to the subtotal

and prints

- the amount of the subtotal
- the amount for tax
- the amount for tip
- total

This is a sample log of the execution of the program (user input is in **bold** and underlined ):  
<br/>

```
subtotal:   37.5

tax (like 10 for 10%):   15
tip (like 10 for 10%):   10
subtotal: 37.5
tax (15.0%): 5.62
tip (10.0%): 3.75
total: 46.87
```

Useful [functions](https://lms1.ute.udn.vn/mod/resource/view.php?id=20469): input, float, print, round, str

Exercise 4

Write a Python program to compute the change to give back to a customer. The program reads the amount to pay and the amount paid, and then prints the change due divided into Vietnamese banknotes: 500,000 VND, 200,000 VND, 100,000 VND, 50,000 VND, 10,000 VND, 5,000 VND, 2,000 VND, and 1,000 VND. This is a sample log of the execution of the program (user input is in **bold** and underlined ):  
<br/>mount to pay: 375000

```
Amount paid:    500000
Change      :   125000 VND
 500000 VND :    0
 200000 VND :    0
 100000 VND :    1
  50000 VND :    0
  20000 VND :    1
  10000 VND :    0
  50000 VND :    1
  20000 VND :    0
  10000 VND :    0
```

Some values ​​​​can be equal to zero:  
<br/>Useful [functions](https://lms1.ute.udn.vn/mod/resource/view.php?id=20469): input, float, int, print, arithmetic operators

Exercise 5

Write a Python program to print a string in a _frame_ . This is a sample log of the execution of the program (user input is in **bold** and underlined ):  
<br/>

```
your string:   Hello World!
++++++++++++++++
+         +
+ Hello World! +
+              +
++++++++++++++++
```

Useful [functions](https://lms1.ute.udn.vn/mod/resource/view.php?id=20469): input, len, print, string repetition operator
Lab 2

Exercise 1

Write a Python program to train kids on addition. Your program should work the following way:

- first the program displays an addition of two integers picked randomly in the range \[100, 999\]
- the program blocks until the user enter the solution of the addition and press the 'enter' key (i.e. the user try to guess the solution of the addition)
- after the user pressed the 'enter' key, the program display a comment

The addition should be nicely formatted with the two numbers stacked. This is a sample log of the execution of the program (user input is in **bold** and underlined):  
<br/>

```
  297
+ 975
----- (enter the result)
1272
Good answer!
  970
+ 632
----- (enter the result)
1503
Wrong answer, correct answer is 1602
```

Useful [functions](https://lms1.ute.udn.vn/mod/resource/view.php?id=20469): randint, print

Exercise 2

Write a Python program to compare the area of two rectangles. The program first asks for the dimensions of both rectangles and then decides which one is the biggest. These are sample logs of the execution of the program (user input is in **bold** and underlined):  
<br/>

```
length of rectangle 1: 4
witdh of rectangle 1: 3
length of rectangle 2: 5
witdh of rectangle 2: 2
rectangle 1 is bigger

length of rectangle 1: 6
witdh of rectangle 1: 4
length of rectangle 2: 8
witdh of rectangle 2: 3
rectangle 1 and 2 have the same area
```

Useful [functions](https://lms1.ute.udn.vn/mod/resource/view.php?id=20469): input, print, float

Exercise 3

Write a Python program to deliver the correct message to a potential driver. The program first asks the user to enter her/his name. Then the program asks for the age of the user.: if the user is less than 18 years old then she/he can't drive a car. If the user is at least 18 years old, the program asks if she/he holds a driver's licence and prints out the adequate message.  
These are sample logs of the execution of the program (user input is in **bold** and underlined):  
<br/>

```
your name? Albert
how old are you? 16
Sorry Albert, you must be over 18 to drive a car
```

```
your name? Helen
how old are you? 18
have you got your driver licence (answer 'y' or 'n')? n
Sorry Helen, you must hold a driver licence to drive a car
```

```
your name? John
how old are you? 21
have you got your driver licence (answer 'y' or 'n')? y
Ok John, have a good trip!
```

Useful [functions](https://lms1.ute.udn.vn/mod/resource/view.php?id=20469): input, print, int

Exercise 4

Write a Python program to solve a quadratic equation. The program first asks to user to input the value of the coefficients a, b and c of the equation a<sup>2</sup> + bx + c = 0, and then prints the solution(s). These are sample logs of the execution of the program (user input is in **bold** and underlined):  
<br/>

```
This program is solving quadratic equation of the form:
   2
a x  + b x + c = 0
a = 1
b = 1
c = 1
no real solution
This program is solving quadratic equation of the form:
   2
a x  + b x + c = 0
a = 1
b = 2
c = 1
one solution: -1.0
This program is solving quadratic equation of the form:
   2
a x  + b x + c = 0
a = 1
b = 1
c = -0.75
two solutions: -1.5, 0.5
```

In order to use the sqrt function from the math module, you should add the following line on top of your program:

import math

and then use the dot notation math.sqrt to call the sqrt function.  
<br/>Useful [functions](https://lms1.ute.udn.vn/mod/resource/view.php?id=20469): input, print, float, math.sqrt

Exercise 5

Write a Python program to convert an amount of seconds into the corresponding day(s), hour(s), minute(s) and second(s). The program does not display amount equal to zero. These are sample logs of the execution of the program (user input is in **bold** and underlined):  
<br/>

```
enter the total number of seconds: 1234567
14 day(s) 6 hour(s) 56 minute(s) 7 second(s)
```

```
enter the total number of seconds: 259200
3 day(s)
```

```
enter the total number of seconds: 18013
5 hour(s) 13 second(s)
```

Useful [functions](https://lms1.ute.udn.vn/mod/resource/view.php?id=20469): input, int, print, arithmetic operators

Exercise 6

Write a Python program to compute the Body Mass Index (BMI). The BMI is given by the following formula:

The program first reads the height and the weight from the user, and then displays the BMI followed by the category the user belongs to. The category is given by the following table:

| **BMI**                                        | **Category**              |
| ---------------------------------------------- | ------------------------- |
| less than or equal to 15                       | very severely underweight |
| greater than 15 and less than or equal to 16   | severely underweight      |
| greater than 16 and less than or equal to 18.5 | underweight               |
| greater than 18.5 and less than or equal to 25 | normal                    |
| greater than 25 and less than or equal to 30   | overweight                |
| greater than 30 and less than or equal to 35   | moderately obese          |
| greater than 35 and less than or equal to 40   | severely obese            |
| greater than 40                                | very severely obese       |

These are sample logs of the execution of the program (user input is in **bold** and underlined):

```
enter your height (in meters): 1.78
enter your weight (in kilograms): 78
your BMI is 24.62
your category is: normal
```

```
enter your height (in meters): 1.80
enter your weight (in kilograms): 55
your BMI is 16.98
your category is: underweight
```

```
enter your height (in meters): 1.65
enter your weight (in kilograms): 70
your BMI is 25.71
your category is: overweight
```

The BMI should be displayed with two digits for the decimal part.  
<br/>Useful [functions](https://lms1.ute.udn.vn/mod/resource/view.php?id=20469): input, print, float, format

Exercise 7

Write a Python program to read the information of a person, compute the age and Body Mass Index (BMI), and display the results in a formatted table, based on the previous exercise

Finally, the program displays the information in the following table format:

```
------------------------------------------------------------------------------------------------
| STT |       Full Name       | Gender | Birth Year | Age | Height | Weight | BMI   | Category |
----------------------------------------------------------------------------------------------
|  1  | Nguyen Van A          | Male   |   2000     |  26 |  1.78  |  78.0  | 24.62 | normal   |
------------------------------------------------------------------------------------------------
```

The BMI should be displayed with **two digits after the decimal point**.

### Useful functions

input, print, float, int, format
Lab 3

**Exercise 1**

Write a Python script to secure the input from the user. The script asks the user to input a positive integer and keep asking for a positive value if the user inputs a value less than or equel to 0. This is a sample log of the execution of the program (user input is in **bold** and underlined):

```
enter a positive integer: -2
enter a positive integer: -1
enter a positive integer: 0
enter a positive integer: 5
your number is: 5
```

Useful [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957): int, input and the forms while and break

Exercise 2

Write a Python program to read N a positive integer from the user and to print the value of the sum 1 + 2 + ... + N. The script must keep asking while the value provided by the user is not positive, just like in exercise 1. This is a sample log of the execution of the program (user input is in **bold** and underlined):

```
enter a positive integer: -2
enter a positive integer: -5
enter a positive integer: 0
enter a positive integer: -1
enter a positive integer: 10
the sum 1 + ... + 10 is 55
```

Useful [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957): int, input, print, range and the forms while, break, for and if

Exercise 3

Write a Python program to compute the factorial of a positive integer provided by the user. Like in the previous exercises, the script must keep asking while the value provided by the user is not positive. This is a sample log of the execution of the program (user input is in **bold** and underlined):

```
enter a positive integer: -3
enter a positive integer: -2
enter a positive integer: 0
enter a positive integer: -1
enter a positive integer: 10
10! is 3628800
```

Useful [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957): int, input, print, range and the forms while, break and for

Exercise 4

Write a Python program to compute the N<sup>th</sup> Fibonacci number, N a positive integer provided by the user. The Fibonacci sequence is defined by:

F<sub>n</sub> = F<sub>n-1</sub> + F<sub>n-2</sub> and F<sub>1</sub> = 1, F<sub>2</sub> = 1

Like in the previous exercises, the script must keep asking while the value provided by the user is not positive. This is a sample log of the execution of the program (user input is in **bold** and underlined):

```
enter a positive integer: -2
enter a positive integer: -3
enter a positive integer: 0
enter a positive integer: -1
enter a positive integer: 10
the 10th Fibonacci number is 55
```

The script should print the correct suffix among "st", "nd", "rd" or "th" depending of the value of N. These are sample logs of the execution of the program (user input is in **bold** and underlined):

```
enter a positive integer: 1
the 1st Fibonacci number is 1

enter a positive integer: 2
the 2nd Fibonacci number is 1

enter a positive integer: 3
the 3rd Fibonacci number is 2

enter a positive integer: 4
the 4th Fibonacci number is 3
```

Useful [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957): int, input, print, range and the forms while, break, for and if

Exercise 5

Write a Python program to read a sequence of non-zero integer from the user and to print the maximum, minimum, count and average of those numbers. The user can enter an arbitrary number of values and must enter the value 0 to stop (0 is not considered as one the number in the sequence, it is only used to say "stop"). This is a sample log of the execution of the program (user input is in **bold** and underlined):

```
enter an integer or 0 to exit: 5
enter an integer or 0 to exit: 10
enter an integer or 0 to exit: 2
enter an integer or 0 to exit: 8
enter an integer or 0 to exit: 12
enter an integer or 0 to exit: 7
enter an integer or 0 to exit: 4
enter an integer or 0 to exit: 0
you entered 7 values
the min and max you entered are 2 and 12
the sum is 48
the average is 6.86
```

Useful [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957): int, input, print, count and the forms while and if
Lab 4

Exercise 1

Write a Python program to extract the filename and the folder information from a Windows filepath. For example, for the filepath

C:\\Program\\Python\\lab2\\test.py

the filename is test.py and the folder information is C:\\Program\\Python\\lab2. This is a sample log of the execution of the program (user input is in **bold** and underlined):  
<br/>

```
file path: C:\Foo\Bar\Gee\test.doc
test.doc
C:\Foo\Bar\Gee
```

Write two versions of your program, one using lists and one using strings only.  
<br/>Useful [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957): input, print, split, join, rfind

Exercise 2

Write a Python program to compute the _minimum_ and the _maximum_ values from a sequence of integers. The user should enter a string made of integer values separated by **exactly** one space. This is a sample log of the execution of the program (user input is in **bold** and underlined):  
<br/>

```
your numbers: 23 12 56 10 43 67 32
min = 10, max = 67
your numbers: 25
min = 25, max = 25
```

Useful [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957): input, print, split, str

Exercise 3

Write a Python program to convert a temperature in degree Celsius into the same temperature in Fahrenheit and vice-versa. The initial scale used is given by the user when she/he inputs the temperature to convert. These are sample logs of the execution of the program (user input is in **bold** and underlined):

```
enter your temperature: 20°C
20°C = 68.00°F
enter your temperature: 100°F
100°F = 37.78°C
enter your temperature: 25°X
unknown scale
```

The converted temperature should be displayed with two digits in the decimal part. Notice that the user must input a string matching the specific format &lt;number&gt;°&lt;scale&gt; where &lt;number&gt; is a float number and &lt;scale&gt; is either the character 'C' or the character 'F' .

Useful [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957): input, float, split, format

Exercise 4

Write a Python program to compute the yearly score and the rating of a student. The user inputs the score of each quarters (three float numbers on the same line spearated by exactly one space) then the program computes and displays the average and the corresponding rating. The following table defines how to compute the rating:

| **Average**                                  | **Rating**  |
| -------------------------------------------- | ----------- |
| less than 7                                  | very poor   |
| greater than or equal to 7 and less than 10  | poor        |
| greater than or equal to 10 and less than 13 | fair        |
| greater than or equal to 13 and less than 16 | good        |
| greater than or equal to 16 and less than 19 | very good   |
| greater than or equal 19                     | outstanding |

These are sample logs of the execution of the program (user input is in **bold** and underlined):  
<br/>

```
enter your quarter scores: 12.5 9.2 11.8
your final score is 11.17
rating: fair
```

```
enter your quarter scores: 18.8 19.5 19.2
your final score is 19.17
rating: outstanding
```

```
enter your quarter scores: 8.2 3.5 2.8
your final score is 4.83
rating: very poor
```

Useful [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957): input, float, split, print  
<br/>

Exercise 5

Write a script which reads 5 distinct integers step by step from the user and print them out in a list. If the user input a number previously selected, the new integer is not added in the list and the script print a message to notify the user that the number was already selected. Example:

```
Enter a number: 2
Enter a number: 1
Enter a number: 2
2 is already in the bag
Enter a number: 3
Enter a number: 1
1 is already in the bag
Enter a number: 5
Enter a number: 3
3 is already in the bag
Enter a number: 7
Your bag: [2, 1, 3, 5, 7]
```

Useful [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957): while, len, input, int, if-else and the in operator

Exercise 6

Redo the previous exercise with the following differences:

- now the user input strings (maybe representing numbers but not necessarily)
- now the user input the strings all at once in the form of a string, each string separated by exactly one space character.

Example:

```
Enter strings separated by exactly one space: A B A C D B A E C
Your bag: ['A', 'B', 'C', 'D', 'E']
```

Useful [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957): input, strip, split, for-in and the not in operator

Exercise 7

Write a script which reads integer numbers step by step from the user, until she/he enter 0 (to mean stop). Then the script prints out the list of all even numbers entered and the list of all odd numbers entered. Example:

```
Enter a number: 3
Enter a number: 1
Enter a number: 2
Enter a number: 5
Enter a number: 4
Enter a number: 7
Enter a number: 8
Enter a number: 6
Enter a number: 0
The even numbers you entered: [2, 4, 8, 6]
The odd numbers you entered: [3, 1, 5, 7]
```

Useful [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957): while, int, input, if-else, break

Exercise 8

Redo the previous exercise but now the user input the numbers all at once in the form of a string, each number separated by exactly one space character. Example:

```
Enter numbers separated by exactly one space: 2 3 1 4 5 9 8 7
The even numbers you entered: [2, 4, 8]
The odd numbers you entered: [3, 1, 5, 9, 7]
```

Useful [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957): input, strip, split, for, if-else, break

Exercise 9

Write a script which randomly prints out a French lottery ticket, that is 5 numbers picked in the range \[1, 49\] and a lucky number picked in the range \[1, 10\]. Example:

```
Your loto: 5, 21, 32, 42, 47 - 9
```

To pick up random integer in a given range, you need to use the method randint from the module random. As shown in the example, the five numbers in the range \[1, 49\] appear sorted increasingly. You can use the method sort to sort a list of number. In this exercise, you need to convert from a list of integer to a list of string.

Useful [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957): while, len, append, if, sort, str, the method join on strings, the method randint from the module random

Exercise 10

Write a script which implements the Sieve of Eratosthène to compute prime numbers. The algorithm will be explained during the class. The script reads the number N of primes to compute (an integer) from the user and then prints out the first N prime numbers. Example:

```
How many prime numbers? 15
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
```

Useful [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957): int, input, while, len, for, if, break, append
Lab 5

Exercise 1

Write a Python program to ask the user for an input text file, then to read each integer from that text file and finally to print the total number of integers and the average value of those integers. The text file must contain only integers as one integer per line. Two such files are provided:

- **short.txt**: a short file with only a few numbers
- **long.txt**: a long file with about 1000 numbers

These are two sample logs of the execution of the program (user input is in **bold** and underlined):

```
enter your file path: short.txt
count: 10 , average: 5.5
enter your file path: long.txt
count: 1000 , average: 7.66
```

Useful [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957): input, with expression, for loop, round

Exercise 2

Write a Python program to read a file which content is the description of some Marvel characters and to write a file with the same content but with a different layout. The file avengers.txt, an example of the input file (provided) have the following structure:

- each character is described using exactly three lines:
  - the first line is the name of the character (like Tony Stark)
  - the second line is the nickname of the character (like IronMan)
  - the third line is the name of the actor playing that character
- the file has a number of lines multiple of three

Here is an excerpt of the avengers.txt file:  
<br/>

```
Tony Parker
IronMan
Robert Downey Jr.
Steve Rogers
Captain America
Chris Evans
...
```

This is a sample log of the execution of the program (user input is in **bold** and underlined):  
<br/>

```
input filepath: avengers.txt
output filepath: new-avengers.txt
Done.
```

Here is an excerpt of the file generated by the script:  
<br/>

```
Name: Tony Parker
Nickname: IronMan
Actor: Robert Downey Jr.
Name: Steve Rogers
Nickname: Captain America
Actor: Chris Evans
...
```

Useful [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957): input, with expression, while loop

Exercise 3

Redo exercise 1 but now, apart from the count and the average, the Python script should also compute the minimum and the maximum values from the file. For this exercise, you're required to use only the _while_ loop construct (no _for_ loop). These are two sample logs of the execution of the program (user input is in **bold** and underlined):  
<br/>

```
enter your file path: short.txt
the min is 1
the max is 10
the average is 5.5
enter your file path: long.txt
the min is -995
the max is 998
the average is 7.66
```

Useful [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957): input, with expression, while loop, readline, round

Exercise 4

Redo exercise 3, now using only the _for_ loop and the string method _readline_ at the same time (why do we need that?)  
<br/>Useful [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957): input, with expression, for loop, readline, round

Exercise 5

Write a Python program to merge the data from two input files into one single file. The cities.txt input file contains the name of some Vietnamese cities (one city name per line) and the temperatures.txt input file contains some data (the annual average temperature) for those cities (one data for one city per line) following this rule: the data of line N of the data file is the data of the city whose name is on line N of the file of city names. Here is an excerpt of the three first lines of the cities.txt file:  
<br/>

```
Cao Bang
Hanoi
Sa Pa
...
```

Here is an excerpt of the three first lines of the temperatures.txt file:

```
23.15
24.55
15.85
...
```

which means that the average annual temperature in Cao Bang is 23.15°C, in Hanoi 24.55°C and in Sa Pa 15.85°C.

This is a sample log of the execution of the program (user input is in **bold** and underlined):  
<br/>

```
enter the city file path: cities.txt
enter the temperature file path: temperatures.txt
enter the output file path: weather.txt
```

Finally, here is an excerpt of the resulting file weather.txt:  
<br/>

```
Cao Bang: 23.15
Hanoi: 24.55
Sa Pa: 15.85
...
```

Useful [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957): input, with expression, while loop, write method

Exercise 6

The financial department of a company produces text files weekly to keep track of the number of hours worked by the employees. Here is an excerpt of such a file (the provided file hoursworked.txt):  
<br/>

```
John
7
6
Alicia
7
6
8
Bill
7
```

The file has one information per line, that information being either the name of the employee or the number of worked hours for a given day for that employee. For example, the previous file shows that John worked 2 days, 7 hours the first day and 6 hours the second day. The file shows then that Alicia worked three days, respectively 7, 6 and 8 hours. Finally, the file shows that Bill worked only one day for 7 hours. So the structure of the file is as follows:

- one line is storing the name of the employee
- each following line having an integer shows the number of hours worked for a given day for that employee
- and so on for the next employees

Write a Python program to read a file having this structure and to produce a new file having the following structure:  
<br/>

```
John: 7, 6 (total: 13)
Alicia: 7, 6, 8 (total: 21)
Bill: 7 (total: 7)
```

The new file is recording the information using one line per employee. On each line, we can find the name of the employee, followed by the hours worked for each day, followed by the total worked hours for the week. This is a sample log of the execution of the program (user input is in **bold** and underlined):  
<br/>

```
input filepath: hoursworked.txt
output filepath: new-hoursworked.txt
Done.
```

Useful [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957): readline, isnumeric, join  
<br/>

Files to download

## **Exercise 1**

Write a Python program to process the data stored in a file such as data.txt. Each line of the file begins with a string, followed by exactly one space character, followed by a floating-point number. The string is the name of a Vietnamese city or province, and the number is the temperature recorded in that location on the same day.

Here is an excerpt of the file:

```
Da Nang 32.5
Ha Noi 34.1
Hue 33.2
Ho Chi Minh City 35.0
Hoi An 31.8
Nha Trang 30.5
Da Lat 22.4
Hai Phong 33.6
Can Tho 34.2
Vinh 35.1
```

Your program should read the file and display the list of all cities and their temperatures in **two columns**:

- The first column is sorted **alphabetically by city name**.
- The second column is sorted **in ascending order by temperature**.

The following is a sample execution of the program:

```
Enter the filepath: data.txt
  By City                         By Temperature
Can Tho       34.2            22.4 Da Lat
Da Lat        22.4            30.5 Nha Trang
Da Nang       32.5            31.8 Hoi An
Ha Noi        34.1            32.5 Da Nang
Hai Phong     33.6            33.2 Hue
Ho Chi Minh City 35.0          33.6 Hai Phong
Hoi An        31.8            34.1 Ha Noi
Hue           33.2            34.2 Can Tho
Nha Trang     30.5            35.0 Ho Chi Minh City
Vinh          35.1            35.1 Vinh
```

Notice that Python does not provide a single function to automatically display data in multiple columns. You have to use the **format() function** to control the width and alignment of each column.

**Useful functions:** open, split, rstrip, print, format, sort

**Note:** All temperatures in the file are measured on the **same day**, so the program only needs to process the city name and its corresponding temperature.

### **Exercise 2**

Write a Python program to read a sequence of twelve temperatures (float numbers), one for each month. The temperatures are given one by one by the user. After reading all values, the program displays their minimum, maximum and average, and then displays the month when the temperature was above average. This is a sample log of the execution of the program (user input is in **bold** and underlined):  
<br/>

```
enter temperature for January: 8.5
enter temperature for February: 10.2
enter temperature for March: 11.7
enter temperature for April: 13.6
enter temperature for May: 16.0
enter temperature for June: 21.3
enter temperature for July: 25.8
enter temperature for August: 27.1
enter temperature for September: 24.4
enter temperature for October: 18.2
enter temperature for November: 15.1
enter temperature for December: 12.7
the minimum temperature is 8.5°C
the maximum temperature is 27.1°C
the average is 17.05
the months the temperature was above average are:
June (21.3°C)
July (25.8°C)
August (27.1°C)
September (24.4°C)
October (18.2°C)
```

To test your code you should work on a subset of the 12 months (like on 4 or 5 months only), so you won't waste your time entering float values.

&nbsp;

### **Exercise 3**

Write a Python script to process a file similar to _readings.txt_. This file consists in a series of float values (one per line) each value being a temperature read by some sensor. The script must display each temperature from the file **only once** together with its number of **occurrences** (i.e. how many times the temperature occurs in the file). Additionally, the temperatures must be displayed in increasing order although they appear in random order in the file. This is a sample log of the execution of the program (user input is in **bold** and underlined):

```
Welcome to the Temperature Counter
Enter the path of the temperature file: readings.txt
20.0 : 8
20.5 : 1
21.0 : 3
21.5 : 5
22.0 : 4
23.0 : 3
23.5 : 2
Thank you for using the Temperature Counter
```

### **Exercise 4**

Write a Python script to convert a CSV file into another CSV file with the same content but with a different data organization. The input file has the following content:  
<br/>

```
2000,3.8,4.6,7.1,9.9,13.6,16.8,18.9,18.5,15.9,12.1,7.1,4.6
2001,3.9,4.8,6.9,10.2,13.8,16.3,18.5,18.9,16.2,12.3,7.6,4.8
2002,3.7,4.9,7.3,10.1,13.9,16.7,19.1,19.2,16.1,12.4,7.9,4.9
2003,3.9,4.5,7.2,9.9,13.6,16.8,18.9,18.5,15.9,12.1,7.6,4.6
2004,3.8,4.8,7.4,10.1,13.4,16.9,19.2,18.9,16.2,12.3,7.1,4.5
2005,4.1,5.1,7.3,10.3,13.6,17.1,19.1,19.0,16.1,12.0,7.6,4.1
2006,4.0,5.0,7.5,10.2,13.5,17.2,19.3,19.1,16.0,12.1,7.1,4.7
2007,4.2,5.1,7.4,10.4,13.7,17.1,19.1,19.2,16.2,12.3,7.6,4.9
2008,4.1,5.2,7.6,9.9,13.5,17.4,19.3,19.1,16.1,12.3,7.1,4.4
2009,4.3,5.3,7.2,10.2,13.4,17.1,19.2,18.9,16.2,12.2,7.6,4.8
2010,4.2,5.0,7.4,10.1,13.6,17.3,19.1,19.0,16.2,11.9,7.1,4.7
2011,4.4,5.2,7.6,10.3,13.7,16.9,19.3,19.1,16.0,12.4,7.6,4.9
2012,4.2,4.9,7.7,10.4,13.6,17.4,19.4,19.2,16.3,12.1,7.1,5.0
2013,4.5,5.3,7.3,10.2,13.7,17.2,19.4,19.0,15.9,12.3,7.6,4.8
2014,4.1,5.4,7.5,10.3,13.5,17.5,19.5,18.9,16.1,12.2,7.1,5.2
2015,4.3,5.2,7.4,10.4,13.7,17.3,19.3,19.2,16.2,12.1,7.6,5.1
2016,4.7,5.3,7.6,10.5,13.8,17.5,19.5,19.3,16.4,12.4,7.1,5.2
```

If you provide this file as input for the script, it will produce a new file with the following content:  
<br/>

```
Month/Year,2000,2001,2002,2003,2004,2005,2006,2007,2008,2009,2010,2011,2012,2013,2014,2015,2016
Jan,3.8,3.9,3.7,3.9,3.8,4.1,4.0,4.2,4.1,4.3,4.2,4.4,4.2,4.5,4.1,4.3,4.7
Feb,4.6,4.8,4.9,4.5,4.8,5.1,5.0,5.1,5.2,5.3,5.0,5.2,4.9,5.3,5.4,5.2,5.3
Mar,7.1,6.9,7.3,7.2,7.4,7.3,7.5,7.4,7.6,7.2,7.4,7.6,7.7,7.3,7.5,7.4,7.6
Apr,9.9,10.2,10.1,9.9,10.1,10.3,10.2,10.4,9.9,10.2,10.1,10.3,10.4,10.2,10.3,10.4,10.5
May,13.6,13.8,13.9,13.6,13.4,13.6,13.5,13.7,13.5,13.4,13.6,13.7,13.6,13.7,13.5,13.7,13.8
Jun,16.8,16.3,16.7,16.8,16.9,17.1,17.2,17.1,17.4,17.1,17.3,16.9,17.4,17.2,17.5,17.3,17.5
Jul,18.9,18.5,19.1,18.9,19.2,19.1,19.3,19.1,19.3,19.2,19.1,19.3,19.4,19.4,19.5,19.3,19.5
Aug,18.5,18.9,19.2,18.5,18.9,19.0,19.1,19.2,19.1,18.9,19.0,19.1,19.2,19.0,18.9,19.2,19.3
Sep,15.9,16.2,16.1,15.9,16.2,16.1,16.0,16.2,16.1,16.2,16.2,16.0,16.3,15.9,16.1,16.2,16.4
Oct,12.1,12.3,12.4,12.1,12.3,12.0,12.1,12.3,12.3,12.2,11.9,12.4,12.1,12.3,12.2,12.1,12.4
Nov,7.1,7.6,7.9,7.6,7.1,7.6,7.1,7.6,7.1,7.6,7.1,7.6,7.1,7.6,7.1,7.6,7.1
Dec,4.6,4.8,4.9,4.6,4.5,4.1,4.7,4.9,4.4,4.8,4.7,4.9,5.0,4.8,5.2,5.1,5.2
```

If you look at the two file contents as matrices, the second one (the output) is the transposition of the first one (the input). This is a sample log of the execution of the program producing the previous file named _out.csv_ (user input is in **bold** and underlined):  
<br/>

```
Welcome to the File Converter
Enter the path of the file to convert: temperatures.csv
Enter the path of the output file: out.csv
Converting temperatures.csv into out.csv... Done!
Thank you for using the File Converter
```

## **Exercise 5**

Redo exercise 3, now using a dictionary to map a temperature with its number of occurrences in the file. Like for the previous version, the script must display the temperatures in increasing order although they appear in random order in the file. This is a sample log of the execution of the program (user input is in **bold** and underlined):

```
Welcome to the Temperature Counter
Enter the path of the temperature file: readings.txt
20.0 : 12
20.5 : 2
21.0 : 6
21.5 : 7
22.0 : 5
23.0 : 5
23.5 : 3
Thank you for using the Temperature Counter
```

## **Exercise 6**

Write a Python script to process files similar to data-2.txt. The file records different kinds of weather data for many cities and provinces in Vietnam for the month of **January 2026**.

The data collected includes:

- the rainfall
- the absolute maximum temperature
- the absolute minimum temperature
- the average maximum temperature
- the average minimum temperature

The script only processes the **rainfall** data; the other data are ignored.

The script reads the file and groups all cities having the same rainfall value.

The program then prompts the user to enter two floating-point values, x and y, and displays all cities whose rainfall is in the range **\[x, y\[**.

Here is a sample execution of the program:

```
Enter the path of the data file: data_2.txt
Enter the minimum value for the range (nothing to exit): 60
Enter the maximum value for the range: 62
Cities with rainfall in the range [ 60.0 , 62.0 [:
[('Da Nang', 61.5), ('Hue', 60.2), ('Hoi An', 61.4)]
```

Another example:

```
Enter the minimum value for the range (nothing to exit): 80
Enter the maximum value for the range: 85
Cities with rainfall in the range [ 80.0 , 85.0 [:
[('Ha Noi', 82.4), ('Hai Phong', 82.3), ('Vinh', 84.2), ('Nam Dinh', 80.2)]
```

The program should continue asking the user to enter a new range. If the user enters **nothing** for the minimum value, the program terminates.

### **Example of data_2.txt**

```
Da Nang 61.5 32.5 18.2 28.4 22.1
Ha Noi 82.4 28.3 10.2 21.5 15.8
Hai Phong 82.3 29.1 11.5 22.0 16.2
Hoi An 61.4 33.0 19.1 28.8 22.5
Hue 60.2 31.8 17.5 27.2 21.0
Nam Dinh 80.2 28.5 10.8 21.8 16.0
Vinh 84.2 29.0 12.1 22.4 16.5
```

## **Exercise 7**

The library of the university found three old books with no cover and with a lot of missing pages. From the records of the library, the manager of the library knows that two of these books are from _William Shakespeare_ and one of these books is from _Sir Francis Bacon_, who are two famous English writers from the 16th century, but he doesn't know who wrote what. So he asks you to design a computer program that could help him to decide what are the two books written by _William Shakespeare_ and what is the one written by _Sir Francis Bacon_. To help you to achieve this, he digitalized the three books and managed to produce three files, each containing only the words appearing in the books (only letters, space and newline characters).

To solve the problem of the library, you can compute word frequency for each of the three books and then compare these frequencies to do document correlation. The frequency of a word in a document is simply obtained by dividing (one hundred time) the number of occurrences of the word in the document by the total number of words in the document. By using word frequency in a document, a "signature" can be found for a given author, based on frequencies of words found in the author's works, and this signature should be consistent across the works of a particular author but vary greatly between authors. There are many ways to quantify the similarity between two texts and you are to use the simple approach below:

- calculate word counts for the two documents and use each document's length to create normalized frequencies so that frequencies can be meaningfully compared between documents of different lengths (i.e., use frequency percentages)
- ignore words whose normalized frequencies are too high or too low to be useful. A good approach is to remove or ignore words with normalized frequencies above 0.1 (10%) or below 0.01 (1%) in both documents
- then, compare the documents: for every word that occurs in both documents, take the difference between the normalized frequencies, square that difference, and add the result to a running sum. The final value of this running sum will be the difference metric, which corresponds to the square of the Euclidean distance between two vectors in the space of shared words in two documents. For two identical documents, this difference should be 0

You have then to compare the three documents two by two using the previous technique, and finally compare the three difference metrics: the lowest difference metric is the one between the two books written by the same author (_William Shakespeare_).
Lab 7: Functions

Exercise 1

Write a Python script to define the following [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957):  
<br/>

- sum: sum(n) returns the value of 1 + 2 + ... + n
- fact1: fact1(n) returns n!. fact1 should use the for construct
- fact2: fact2(n) returns n!. fact2 should be recursive
- fib1: fib1(k) returns the k<sup>th</sup> number of the FIbonacci serie. fib1 should use the for construct
- fib2: fib2(k) returns the k<sup>th</sup> number of the FIbonacci serie. fib2 should be recursive
- fib_list: fib_list(n) returns the list of the n first numbers of the FIbonacci serie
- expo1: expo1(k) returns an approximation of the e number up to rank k, using the fact1 function
- expo2: expo2(k) returns an approximation of the e number up to rank k, **without** using any fact function

Exercise 2

Write a Python program to display a table of a range of Celsius temperatures and their Fahrenheit equivalents. The range is given by the user as two integers. If the first value is less or equal than the second, the temperatures appear in the table in increasing order, else there are displayed in decreasing order.This is a sample log of the execution of the program (user input is in **bold** and underlined):  
<br/>

```
enter the start value: 20
enter the end value: 30
Celsius Fahrenheit
   20     68.00
   21     69.80
   22     71.60
   23     73.40
   24     75.20
   25     77.00
   26     78.80
   27     80.60
   28     82.40
   29     84.20
   30     86.00
```

You must define and use a function celsius_to_fahrenheit to convert from Celsius to Fahrenheit temperature.  
<br/>

Exercise 3

Redo exercise 2 with the following change: now the user can choose the target scale (Fahrenheit or Celsius). This is a sample log of the execution of the program (user input is in **bold** and underlined):

```
enter the target unit ('C' or 'F'): F
enter the start value: 50
enter the end value: 40
Celsius Fahrenheit
  50      122.00
  49      120.20
  48      118.40
  47      116.60
  46      114.80
  45      113.00
  44      111.20
  43      109.40
  42      107.60
  41      105.80
  40      104.00
enter the target unit ('C' or 'F'): C
enter the start value: 50
enter the end value: 60
Fahrenheit Celsius
    50      10.00
    51      10.56
    52      11.11
    53      11.67
    54      12.22
    55      12.78
    56      13.33
    57      13.89
    58      14.44
    59      15.00
    60      15.56
```

If the target input by the user is not correct, the program keep asking:

```
enter the target unit ('C' or 'F'): X
enter the target unit ('C' or 'F'): A
enter the target unit ('C' or 'F'): C
enter the start value: 100
enter the end value: 105
Fahrenheit Celsius
   100      37.78
   101      38.33
   102      38.89
   103      39.44
   104      40.00
   105      40.56
```

You must define and use [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957) celsius_to_fahrenheit and fahrenheit_to_celsius to convert from one scale to another

Exercise 4

Write a Python code to play a guessing game: the program pick up a random integer and allows the user to make guesses until she/he gets it right. For each incorrect guess the program tells the user whether her/his answer is too high or too low. Finally when the user guess the secret number, the program displays a congratulation message together with the total number of guesses used by the user. The secret number must be picked up in the range \[1,100\]. The user can play multiple games. At the end, the progam displays the overall results for all game played, including the total number of games played, the total number of guesses for all games, the average number of guesses per game and the best game (i.e. the least number of guesses used in one game). This is a sample log of the execution of the program (user input is in **bold** and underlined):  
<br/>

```
Welcome to the Guessing Game
I'm thinking of a number between 1 and 100, try to guess it!
your guess: 50
too high
your guess: 25
too high
your guess: 12
too low
your guess: 18
too low
your guess: 21
too low
your guess: 23
Congratulations, you guessed it in 6 guess(es)
Do you want to play again (enter 'y' or 'n'): y
I'm thinking of a number between 1 and 100, try to guess it!
```

your guess: **50**  
too low  
your guess: **75**  
too high  
your guess: **62**  
too low  
your guess: **68**  
too high  
your guess: **65**  
<br/>

```
Congratulations, you guessed it in 5 guess(es)
Do you want to play again (enter 'y' or 'n'): y
I'm thinking of a number between 1 and 100, try to guess it!
your guess: 50
too high
your guess: 25
too high
your guess: 12
too high
your guess: 6
Congratulations, you guessed it in 4 guess(es)
Do you want to play again (enter 'y' or 'n'): n
         Total games: 3
       Total guesses: 15
     Average guesses: 5.0
           Best game: 4
Thank you for using the Guessing Game
```

If the user gives an answer different from 'y' or 'n' to the question the program asks again:

```
Do you want to play again (enter 'y' or 'n'): x
Do you want to play again (enter 'y' or 'n'): yes
Do you want to play again (enter 'y' or 'n'): oui
Do you want to play again (enter 'y' or 'n'): y
I'm thinking of a number between 1 and 100, try to guess it!
....
```

If the user does not input a positive integer to the question "your guess" the program asks again:  
<br/>

```
your guess: xyz
please enter a positive integer
your guess: -12
please enter a positive integer
your guess: 50
too high
```

You must define and use **three** [functions](https://lms.ute.udn.vn/mod/resource/view.php?id=19957), one function to play one game, one function to check if the user wants to play again and one function to display the final results.
## **Lab 8: Matplotlib**

&nbsp;

This lab has supporting files and script skeletons you are to complete. All the supporting files are in the zip archive _lab8.zip_ (download below).

## **Exercise 1**

## **Exercise 1. Plotting Daily Temperature Data**

A temperature sensor records the daily temperature over a period of 12 days.

Use the following measurements:

```
import matplotlib.pyplot as plt
```

Use the following data:

```
days = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
temps = [24, 25, 26, 28, 29, 30, 28, 27, 26, 25, 27, 29]
```

Write a Python program to:

1. Store the day numbers and temperature measurements in two separate lists.
2. Use Matplotlib's plot() function to draw a line chart of temperature versus day.
3. Add an appropriate title, x-axis label, and y-axis label.
4. Display the plot.

&nbsp;

## **Exercise 2. Plotting Daily Humidity Measurements**

A humidity sensor records the relative humidity over a period of 12 days.

Use the following measurements:

```
import numpy as np
import matplotlib.pyplot as plt
humidity = [68, 66, 64, 61, 58, 55, 57, 60, 63, 65, 62, 59]
```

Write a Python program to:

1. Use numpy.arange() to generate the day numbers from 1 to 12.
2. Store the humidity measurements in a list.
3. Use Matplotlib's scatter() function to plot humidity versus day.
4. Add an appropriate title, x-axis label, and y-axis label.
5. Display the plot.

Make sure that the number of day values matches the number of humidity measurements.

## **Exercise 3. Generating and Plotting Random Light Intensity**

An environmental monitoring system records light intensity once per day over a period of 12 days. In this exercise, both the day numbers and the light intensity measurements are generated using NumPy.

Write a Python program to:

1. Import numpy and matplotlib.pyplot.
2. Use numpy.arange() to generate day numbers from 1 to 12.
3. Use numpy.random.uniform() to generate 12 random floating-point light intensity values within the range from 100.00 to 1000.00 lux.
4. Round each light intensity value to two decimal places.
5. Use Matplotlib's bar() function to plot light intensity versus day.
6. Add an appropriate title, x-axis label, and y-axis label.
7. Display the plot.

### **Notes**

- Use numpy.arange() to generate the day numbers.
- Use numpy.random.uniform() to generate random light intensity values.
- Use numpy.round() to round the values to two decimal places.
- Each bar represents the light intensity measured on one day.

## **Exercise 4. Generating, Saving, Reading, and Plotting Environmental Data**

An environmental monitoring system records temperature, relative humidity, and light intensity over a period of 12 days.

In this exercise, you will reuse the data generation techniques from Exercises 1, 2, and 3. You will save the generated measurements to a text file and then read the file to plot the data.

Write a Python program to:

1. Generate day numbers from 1 to 12 using numpy.arange().
2. Define a list of temperature measurements for the 12 days.
3. Define a list of humidity measurements for the 12 days.
4. Generate 12 random floating-point light intensity values between 100 and 1000 lux. Round each value to two decimal places.
5. Save the day number, temperature, humidity, and light intensity for each day to a text file named environment.txt. Each line must contain three values separated by spaces, in the following order:

```
day temperature humidity light
```

Example data:

```
1  22.5 72 280
2  23.0 70 300
3  24.0 68 320
4  25.0 65 350
5  26.0 63 380
6  27.0 60 420
7  28.0 58 450
8  29.0 55 500
9  30.0 53 540
10 29.0 56 510
11 28.0 59 470
12 27.0 62 430
```

6. Open environment.txt and read the saved data.
7. Store the four columns in four separate lists.
8. Use Matplotlib to create four plots within a single figure:
   - Plot temperature versus day using plot().
   - Plot relative humidity versus day using scatter().
   - Plot light intensity versus day using bar().
   - Plot all three measurements together in a combined plot using plot(), with appropriate labels and a legend.
9. Add an appropriate title and axis labels to each plot.
10. Display the plots.

### **Notes**

- Use numpy.arange() to generate the day numbers.
- Use numpy.random.uniform() and numpy.round() to generate the light intensity measurements.
- Use a for loop to write one day's measurements per line. Use an f-string to format the values and \\n to start a new line.

For example: f"{days\[i\]} {temps\[i\]} {humidity\[i\]} {light\[i\]}\\n".

- Use open() to write data to and read data from the text file. Use line.split() to separate the values in each line. The resulting values are strings, so convert them using int() or float() before storing them in the appropriate lists.
- Convert values read from the file to the appropriate numeric types.
- Make sure the number of measurements is the same for all three variables.
- The plots must use data read from the file, not the original lists.

## **Exercise 5. Menu-Driven Temperature Data Analysis and Visualization**

An environmental monitoring system records the daily temperature over a period of 12 days. The measurements are stored in two lists.

```
days = list(range(1, 13))
temps = [24.0, 25.2, 26.1, 27.8, 29.0, 30.2,
         28.6, 27.4, 26.3, 25.7, 26.8, 28.1]
```

Write a Python program to analyze and visualize the temperature measurements using functions and a menu-driven interface.

### **Requirements**

**Part A. Data Processing**

1. Define a function find_max(temps) that returns the maximum temperature.
2. Define a function find_min(temps) that returns the minimum temperature.
3. Define a function calculate_average(temps) that calculates and returns the average temperature.
4. Define a function count_above_average(temps) that counts the number of measurements greater than the average temperature.
5. Define a function find_days_with_value(days, temps, value) that returns all days on which the specified temperature value occurs.

**Part B. Data Visualization**

6. Define a function plot_temperature(days, temps, highlight_days=None) to:
   - Plot temperature versus day using plot().
   - Highlight the specified day or days using scatter().
   - Add an appropriate title, axis labels, and legend.
   - Display the plot.
7. Use the plotting function to support the following operations:
   - Plot the daily temperature measurements and highlight the maximum temperature.
   - Plot the daily temperature measurements and highlight the minimum temperature.
   - Plot the daily temperature measurements and highlight all measurements above the average temperature.
8. When highlighting a measurement, display its temperature value and corresponding day number in the plot.

**Part C. Menu-Driven Interface**

9. Create the following menu:

```
===== TEMPERATURE DATA ANALYSIS =====
1. Find the maximum temperature
2. Find the minimum temperature
3. Calculate the average temperature
4. Count measurements above the average
5. Plot temperature and highlight the maximum
6. Plot temperature and highlight the minimum
7. Plot temperature and highlight measurements above average
8. Display all temperature statistics
0. Exit
```

19. Use a while loop to repeatedly display the menu until the user selects 0.
20. Call the appropriate function according to the user's choice and display the result or plot.
21. Display an error message when the user enters an invalid menu option.

### **Notes**

- Use max(), min(), sum(), and len() where appropriate.
- Use a loop or list comprehension to identify the days that satisfy a given condition.
- Use plot() to display the complete temperature series and scatter() to highlight selected measurements.
- Use annotate() to display the day number and temperature value near each highlighted point.
- Use label and legend() to distinguish the temperature series from the highlighted measurements.
- Reuse the same plotting function for the maximum, minimum, and above-average operations.
- A measurement is above average only if it is strictly greater than the average temperature.
- The program must continue running until the user selects 0.
Exercise 1. Create and Read a CSV File

Objective

Practice creating, writing, and reading CSV files, calculating monthly average values, and visualizing environmental data.

Requirements

Part 1. Generate Daily Data

1. Generate temperature and humidity data for 12 months, assuming 30 days per month.
2. Create three lists:
   - days: Day numbers from 1 to 360.
   - temps: Daily temperature values in degrees Celsius.
   - humidity: Daily humidity values in percent.

Part 2. Create and Write a CSV File

1. Create a file named environment.csv.
2. Write the following column headers:

```
Day,Temperature,Humidity
```

3. Write all 360 daily records to the file using csv.writer().

Part 3. Read and Process the CSV File

1. Read the data using csv.reader().
2. Store the data in three lists.
3. Group the records into 12 months, with 30 days per month.
4. Calculate the monthly average temperature and humidity.
5. Store the results in monthly_avg_temps and monthly_avg_humidity.

Part 4. Display and Visualize the Results

1. Display a table of monthly average temperatures and humidity.
2. Create one figure containing two subplots:
   - Plot monthly average temperature using plot().
   - Plot monthly average humidity using plot().
3. Add titles, axis labels, units, and grids.

Notes

- Import csv, random, and matplotlib.pyplot.
- Use random.uniform() to generate measurement values.
- Convert numerical strings to appropriate numerical types when reading the CSV file.
- Calculate monthly averages using data read from the CSV file.
- Each month contains 30 records.

Exercise 2. Extend CSV Data and Visualize Monthly Averages

Objective

Practice extending a CSV file with a new data field, reading CSV data, calculating monthly averages, and visualizing environmental measurements.

Requirements

Part 1. Extend the CSV File

1. Read the data from environment.csv created in Exercise 6.
2. Generate a random light intensity value for each day, ranging from 100 to 1000 lux.
3. Create a new CSV file named environment_v2.csv with four fields:

```
Day,Temperature,Humidity,LightIntensity
```

4. Write all 360 records to the new file, preserving the original temperature and humidity values and adding the light intensity values.

Part 2. Read and Process the Data

1. Read environment_v2.csv using csv.reader().
2. Store the data in four lists: days, temps, humidity, and light.
3. Divide the records into 12 months, with 30 days per month.
4. Calculate the monthly average temperature, humidity, and light intensity.
5. Store the results in three lists:
   - monthly_avg_temps
   - monthly_avg_humidity
   - monthly_avg_light

Part 3. Display and Visualize the Results

1. Display a table of monthly average values for all three measurements.
2. Create one figure containing three subplots:
   - Plot monthly average temperature using plot().
   - Plot monthly average humidity using plot().
   - Plot monthly average light intensity using bar().
3. Add titles, axis labels, units, and grids where appropriate.
4. Round all average values to two decimal places when displaying the results.

Notes

- Import csv, random, and matplotlib.pyplot.
- Use csv.reader() to read data and csv.writer() to write data.
- Convert numerical strings to int or float when reading the file.
- Calculate monthly averages using data read from environment_v2.csv.
- Each month contains exactly 30 records.

Exercise 3. Filtering, Sorting, and Searching Environmental Data

Objective

Practice filtering, sorting, and searching daily environmental measurements stored in a CSV file.

Requirements

Part 1. Read the CSV File

1. Read the data from environment_v2.csv.
2. Store the data in four lists:
   - days
   - temps
   - humidity
   - light
3. Convert the measurement values to appropriate numerical types.

Part 2. Filter Data

1. Ask the user to enter a temperature threshold.
2. Find all days when the temperature is higher than the threshold.
3. Display the day number, temperature, humidity, and light intensity for each matching record.
4. Count and display the number of matching days.

Part 3. Search for Measurement Extremes

Find and display:

1. The day with the highest temperature.
2. The day with the lowest temperature.
3. The day with the highest light intensity.
4. The day with the lowest humidity.

Display the corresponding measurement values and day numbers.

Part 4. Sort Data

1. Sort the daily records by temperature in ascending order.
2. Display the five days with the highest temperatures.
3. Display the five days with the lowest temperatures.

Ensure that each temperature remains associated with its correct day, humidity, and light intensity.

Part 5. Apply Multiple Conditions

Ask the user to enter a temperature threshold and a minimum humidity value.

Find all days satisfying both conditions:

- Temperature is higher than the specified threshold.
- Humidity is higher than the specified minimum.

Display the matching records or an appropriate message if no records satisfy the conditions.

Notes

- Use csv.reader() to read the data.
- Use if statements and logical operators to filter records.
- Use max(), min(), and index() to identify extreme values.
- Use sorted() to sort records.
- Consider using zip() to keep related measurements associated with the correct day.
- Handle cases where no records match the filtering conditions.

Exercise 4. Mobile Base Station Location and Coordinate Analysis

Objective

Practice creating and reading CSV files, processing coordinate data, calculating basic statistics, and visualizing mobile base station locations using Python.

Part 1. Create a CSV File

1. Create a CSV file named stations.csv.
2. The file contains three fields: Station, X, and Y.
3. Enter the following data for six mobile base stations:

| **Station** | **X (m)** | **Y (m)** |
| ----------- | --------- | --------- |
| S1          | 100       | 200       |
| S2          | 200       | 350       |
| S3          | 300       | 250       |
| S4          | 400       | 450       |
| S5          | 500       | 300       |
| S6          | 600       | 400       |

4. Write the data to the CSV file using csv.writer().

Part 2. Read and Process the CSV File

1. Read stations.csv using Python's csv module.
   1. Store the station names and coordinates in three lists: stations, x_coords, and y_coords.
   2. Calculate the minimum and maximum X coordinates.
   3. Calculate the minimum and maximum Y coordinates.
   4. Calculate the average X and Y coordinates.
   5. Identify the stations with the largest and smallest Y coordinates.
   6. Display the results clearly.

Part 3. Visualize the Stations

Use matplotlib.pyplot to visualize the stations with a scatter plot.

1. Use scatter() to display the station locations.
2. Use annotate() to label each station.
3. Add a title, axis labels, grid, and legend.
4. Set an equal aspect ratio so that distances along the X and Y axes use the same scale.

Notes

1. Convert coordinate values read from the CSV file into numeric values.
2. Use Python's built-in functions such as min(), max(), sum(), and len() where appropriate.

Exercise 5: Design and Compare Main Cable Routes

Objective

Extend Exercise 8 by designing a horizontal main cable route and connecting each mobile base station to it using a vertical branch cable.

The main cable route is represented by the equation : y= route_y\]

Part 1. Read Station Coordinates

Reuse stations.csv and the coordinate-processing techniques developed in Exercise 8.

Part 2. Construct the Cable Route

1. Ask the user to enter the Y coordinate of the main cable route, route_y.
2. Use numpy.linspace() to generate at least 100 X coordinates between the minimum and maximum station X coordinates.
3. Use numpy.full() or numpy.ones() to generate the corresponding constant Y coordinates for the main cable route.
4. Calculate the vertical branch cable length for each station using:

d_i= |y_i - route_y |

5. Calculate the total branch cable length:

Part 3. Visualize the Cable Network

1. Reuse the station plotting and labeling techniques developed in Exercise 4.
2. Draw the horizontal main cable route.
3. Draw a vertical branch cable connecting each station to the main cable.
4. Use different colors or line styles to distinguish stations, the main cable, and branch cables.
5. Add a title, axis labels, grid, and legend.
6. Set an equal aspect ratio.

Part 4. Compare Two Cable Routes

1. Display the length of each branch cable and the total branch cable length for the first route.
2. Ask the user to enter a second value of route_y.
3. Calculate the total branch cable length for the second route.
4. Compare the two totals and identify which route requires less branch cable.

Notes

- The total branch cable length does not include the horizontal main cable length.
- The model assumes a flat coordinate plane and ignores terrain, obstacles, and installation costs.
- The purpose of this exercise is to practice coordinate processing, numerical calculations, and visualization. The optimal route will be investigated in Exercise 6.

Exercise 6: Find the Optimal Main Cable Route

Objective

Extend Exercise 5 by finding the horizontal main cable route that minimizes the total length of the vertical branch cables.

The main cable route is represented by:

y=a

where (a) is the Y coordinate to be determined.

Part 1. Read Station Coordinates

Reuse stations.csv and the coordinate-processing techniques developed in Exercise 8.

Part 2. Find the Optimal Main Cable Route

1. Collect the Y coordinates of all stations.
2. Sort the Y coordinates in ascending order.
3. Determine the median of the Y coordinates.
4. Use the median to determine an optimal value of (a), representing the Y coordinate of the main cable route.
5. Calculate the branch cable length for each station:

d_i=|y_i-a|

6. Calculate the minimum total branch cable length:

L_{\\min=}\\sum_{i=1}^n\\left|y_i-route_{}\_-y\\right|

7. Display the equation of the optimal main cable route and the minimum total branch cable length.

Part 3. Visualize the Optimal Cable Network

Reuse the visualization techniques developed in Exercises 4 and 5.

1. Display all mobile base stations and their labels.
2. Draw the optimal horizontal main cable route.
3. Draw the vertical branch cables connecting each station to the main cable.
4. Distinguish the main cable and branch cables using different colors or line styles.
5. Add a title, axis labels, grid, legend, and equal aspect ratio.

Part 4. Compare the Optimal Route with a User-Selected Route

1. Ask the user to enter another value of (a).
2. Calculate the total branch cable length for the user-selected route.
3. Compare this result with the minimum total branch cable length.
4. Display the difference in total branch cable length between the two routes.

Notes

- The median minimizes the sum of absolute distances from the station Y coordinates to a horizontal line.
- If the number of stations is even, every value between the two middle sorted Y coordinates is optimal.
- Use Python's built-in list-processing functions to find the median. Using numpy.median() is also acceptable if permitted by the instructor.
- The total branch cable length excludes the horizontal main cable length.
- The model ignores terrain, obstacles, and installation costs.
Exercise 1. Input, CSV File Handling and Introduction to Dictionary

Objective

The objective of this exercise is to practice collecting data using keyboard input, creating and reading CSV files, displaying tabular data, and performing basic operations with Python dictionaries.

Students will create a climate dataset for several cities, save the data to a CSV file, read the file, and convert the data into a Python dictionary.

Part 1. Entering City Climate Data

Write a Python program that allows users to enter climate information for multiple cities.

Each city must have the following information:

| **Field**     | **Description**                         | **Data type** |
| ------------- | --------------------------------------- | ------------- |
| `city_name`   | Name of the city                        | String        |
| `region_code` | Regional code                           | String        |
| `temperature` | Average annual temperature (°C)         | Float         |
| `rainfall`    | Annual rainfall (mm)                    | Float         |
| `sunshine`    | Average daily sunshine duration (hours) | Float         |
| `humidity`    | Average relative humidity (%)           | Float         |

**Regional code :**

- **Hà Nội:** 24
- **TP. Hồ Chí Minh:** 28
- **Đà Nẵng:** 236
- **Hải Phòng:** 225
- **Cần Thơ:** 292
- **Đồng Nai:** 251...

**Requirements:**

1. Allow the user to enter information for at least 5 cities.
2. Use input() to collect the information of each city.
3. Convert numerical inputs to appropriate data types.
4. Store the information of each city in a suitable data structure.
5. Display the entered information.

Part 2. Creating a CSV File

Write the city information entered in Part 1 to a CSV file named cities.csv.

**Requirements:**

1. Open cities.csv using write mode.
2. Write the following column headings:

```
CityName,RegionCode,Temperature,Rainfall,Sunshine,Humidity
```

3. Write the information of each city on a separate row.
4. Use the csv module to write the CSV file.
5. Close the file after writing.
6. Open cities.csv using a spreadsheet application or text editor to examine its contents.

Part 3. Reading and Displaying CSV Data

Read the information from cities.csv.

**Requirements:**

1. Open the file using read mode.
2. Use csv.reader to read the file.
3. Read and display the column headings.
4. Display the city information in a formatted table.
5. Display the total number of cities.
6. Calculate and display the average temperature of all cities.

Part 4. Converting CSV Data into a Dictionary

Use the data read from cities.csv to create a dictionary named cities.

The required structure is:

```
cities = {
    "Da Nang": {
        "region_code": "C",
        "temperature": 26.5,
        "rainfall": 2500.0,
        "sunshine": 5.2,
        "humidity": 82.0
    }
}
```

The values above are only an example of the required structure. Use the data entered in Part 1.

**Requirements:**

1. Use the city name as the key of the outer dictionary.
2. Store the remaining city information in an inner dictionary.
3. Convert numerical fields to float when reading from the CSV file.
4. Display the complete cities dictionary.
5. Display the information of a selected city.
6. Display the temperature of a selected city using its dictionary key.
7. Display all city names using the keys() method.
8. Display all climate parameters of a selected city using items().

Part 5. Basic Dictionary Operations

Use the cities dictionary created in Part 4.

**Requirements:**

1. Search for a city by its name.
2. Check whether a city exists before accessing its information.
3. Find all cities with an average temperature higher than 26°C.
4. Find the city with the highest temperature.
5. Find the city with the lowest rainfall.
6. Calculate the average humidity of all cities.
7. Modify the temperature of a selected city.
8. Add a new parameter named wind_speed to a selected city.
9. Delete the wind_speed parameter using pop().
10. Display the dictionary after the modifications.

Part 6. Sorting Dictionary Data

Use the sorted() function to sort the city information.

**Requirements:**

1. Sort cities by temperature in ascending order.
2. Sort cities by temperature in descending order.
3. Sort cities by annual rainfall in descending order.
4. Sort cities by sunshine duration in ascending order.
5. Display the city name and the corresponding value after each sorting operation.

Hint: Use a lambda expression to access the required value in the inner dictionary.

Part 7. Writing Dictionary Data to a New CSV File

Write the updated cities dictionary to a new CSV file named cities_output.csv.

**Requirements:**

1. Write the column headings.
2. Write all city information, including any updated values.
3. Use the csv.writer method.
4. Open cities_output.csv and check its contents.

Part 8. Summary

Answer the following questions:

1. What is the purpose of the input() function?
2. What is the difference between a CSV row and a dictionary item?
3. Why must numerical values be converted when reading data from a CSV file?
4. How can CSV data be converted into a dictionary?
5. How can a value be accessed in a dictionary?
6. What are the purposes of the keys() and items() methods?
7. How can dictionary data be sorted according to a value stored in an inner dictionary?

Exercise 2. Creating and Manipulating Python Dictionaries

Objectives

After completing this exercise, students will be able to:

- Understand the structure of a Python Dictionary.
- Create a Dictionary from data read from a CSV file.
- Access, add, modify, and delete Dictionary elements.
- Traverse and search for Dictionary elements.
- Apply filtering, statistical calculations, and sorting to Dictionary data.

Part 1. Creating a Dictionary from a CSV File

In this part, you will reuse the cities.csv file created in Exercise 1. The file contains climate information about several cities.

**Requirements:**

1. Open and read the cities.csv file using the csv module.
2. Display the data in a formatted table.
3. Select one city from the file and create a one-level Dictionary named city.
4. Use the following fields as Dictionary keys:
   - city_name: City name.
   - region_code: Region code.
   - temperature: Average annual temperature (°C).
   - rainfall: Annual rainfall (mm).
   - sunshine: Average daily sunshine duration (hours).
   - humidity: Average relative humidity (%).
5. Convert numerical values to appropriate numeric data types.
6. Display the Dictionary and its number of elements using len().

Part 2. Accessing Dictionary Elements

Perform the following operations on the city Dictionary:

1. Access each value using its key.
2. Access values using the get() method.
3. Check whether a specific key exists using the in operator.
4. Try accessing a key that does not exist. Compare the behavior of \[\] and get().
5. Display all keys and values using keys() and values().

Part 3. Adding and Modifying Dictionary Elements

Perform the following operations:

1. Add two new elements:
   - population: Population of the city.
   - area: Area of the city (km²).
2. Modify the temperature and humidity values.
3. Use the update() method to add or modify multiple elements.
4. Display the Dictionary after each operation.

Part 4. Deleting Dictionary Elements

Perform the following operations:

1. Delete the area element using del.
2. Delete the population element using pop().
3. Create a temporary Dictionary and remove all its elements using clear().
4. Explain the differences between del, pop(), and clear().

Part 5. Traversing and Displaying Dictionary Data

Perform the following operations:

1. Traverse the Dictionary using a for loop.
2. Display all keys and values using items().
3. Display the Dictionary data in a formatted table.
4. Count and display the total number of elements.

Part 6. Working with Monthly Temperature Data

Create a Dictionary named monthly_temperature to store the average temperature of 12 months in a year.

Use month names as keys (January, February, ..., December) and temperature values as numeric data.

**Requirements:**

1. Create the Dictionary with 12 key-value pairs. Students must provide their own temperature values.
2. Display all monthly temperatures.
3. Access the temperature of a selected month.
4. Check whether a specified month exists in the Dictionary.
5. Find and display:
   - The highest monthly temperature and its corresponding month.
   - The lowest monthly temperature and its corresponding month.
   - The average temperature of the 12 months.
6. Sort and display the monthly temperatures:
   - In ascending order.
   - In descending order.

Part 7. Searching and Filtering Dictionary Data

Use the monthly_temperature Dictionary to perform the following tasks:

1. Find all months with temperatures higher than 25°C.
2. Find all months with temperatures lower than 20°C.
3. Allow the user to enter a temperature threshold and display all months whose temperatures exceed that threshold.
4. Display a suitable message if no month satisfies the search condition.
5. Count the number of months with temperatures higher than the annual average temperature.

Part 8. Questions

1. What is a Dictionary in Python?
2. How is a Dictionary different from a List?
3. Can two elements in a Dictionary have the same key?
4. What is the difference between accessing an element using \[\] and get()?
5. What is the difference between keys(), values(), and items()?
6. What is the difference between del, pop(), and clear()?
7. How can a Dictionary be sorted by its values?
8. What are the advantages of using a Dictionary to store and process data?

Exercise 3. Working with Nested Dictionaries

Objectives

After completing this exercise, students will be able to:

- Understand and create Nested Dictionaries in Python.
- Store information about multiple cities using nested data structures.
- Access and modify elements at different dictionary levels.
- Add and delete cities and their corresponding information.
- Traverse, search, filter, and sort Nested Dictionary data.
- Perform basic statistical analysis using Nested Dictionaries.

Part 1. Creating a Nested Dictionary

In this part, you will reuse the cities.csv file created in Exercise 1.

The file contains climate information about several cities, including city name, region code, temperature, rainfall, sunshine duration, and humidity.

**Requirements:**

1. Read the cities.csv file using the csv module.
2. Convert the CSV data into a Nested Dictionary named climate_data.
3. Use each city name as the outer dictionary key.
4. Store the remaining information in an inner Dictionary for each city.

The Nested Dictionary should have the following structure:

```
climate_data = {
    "Da Nang": {
        "region_code": "C",
        "temperature": 26.5,
        "rainfall": 2500.0,
        "sunshine": 5.2,
        "humidity": 82.0
    },
    "Ha Noi": {
        "region_code": "N",
        "temperature": 24.5,
        "rainfall": 1800.0,
        "sunshine": 4.5,
        "humidity": 78.0
    }
}
```

The values above are illustrative. Use the actual data in your cities.csv file.

5. Convert numerical fields to appropriate numeric data types.
6. Display the complete Nested Dictionary.
7. Display the total number of cities.

Part 2. Accessing Nested Dictionary Elements

Use climate_data to perform the following operations:

1. Display the information of a selected city.
2. Access the temperature, rainfall, sunshine, and humidity of a selected city.
3. Access elements using two levels of keys.
4. Check whether a specified city exists in the outer Dictionary.
5. Check whether a specified parameter exists in the inner Dictionary.
6. Use get() to safely access a selected parameter.
7. Display the information of all cities.

Part 3. Adding and Modifying Nested Dictionary Elements

Perform the following operations:

1. Add a new city with its climate information.
2. Add a new parameter named wind_speed to a selected city.
3. Modify the temperature and rainfall of a selected city.
4. Use update() to add or modify multiple parameters of a city.
5. Display the Nested Dictionary after each operation.

Part 4. Deleting Nested Dictionary Elements

Perform the following operations:

1. Delete the wind_speed parameter from a selected city.
2. Delete a selected climate parameter using pop().
3. Delete an entire city from climate_data.
4. Display the Nested Dictionary after each operation.
5. Explain the difference between deleting an inner element and deleting an entire city.

Part 5. Traversing and Displaying Nested Dictionary Data

Perform the following operations:

1. Use nested for loops to traverse all cities and their climate parameters.
2. Use keys() and items() to access Dictionary elements.
3. Display the information of all cities in a formatted table.
4. Count and display the total number of cities.
5. Count and display the total number of climate parameters for each city.

Part 6. Searching and Filtering Nested Dictionary Data

Perform the following operations:

1. Find all cities with an average annual temperature higher than 26°C.
2. Find all cities with annual rainfall greater than 2,000 mm.
3. Find all cities with average humidity lower than 80%.
4. Allow the user to enter a temperature threshold and display cities whose temperatures exceed that threshold.
5. Find the city with the highest average annual temperature.
6. Find the city with the lowest annual rainfall.
7. Display a suitable message if no city satisfies a search condition.

Part 7. Statistical Analysis and Sorting

Use climate_data to perform the following tasks:

1. Calculate the average annual temperature of all cities.
2. Calculate the average annual rainfall of all cities.
3. Calculate the average humidity of all cities.
4. Sort cities by average annual temperature:
   - In ascending order.
   - In descending order.
5. Sort cities by annual rainfall in descending order.
6. Sort cities by average daily sunshine duration in ascending order.
7. Display the sorted results in a formatted table.

Part 8. Questions

1. What is a Nested Dictionary?
2. How is a Nested Dictionary different from a normal Dictionary?
3. How can you access an element inside a Nested Dictionary?
4. How can you add a new key-value pair to an inner Dictionary?
5. How can you delete an entire city from a Nested Dictionary?
6. How can nested for loops be used to traverse a Nested Dictionary?
7. How can you sort a Nested Dictionary by a specific parameter?
8. What are the advantages of using Nested Dictionaries to organize data?