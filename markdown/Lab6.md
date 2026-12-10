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