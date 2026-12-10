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