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