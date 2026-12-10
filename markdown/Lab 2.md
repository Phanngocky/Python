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