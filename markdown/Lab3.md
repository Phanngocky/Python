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