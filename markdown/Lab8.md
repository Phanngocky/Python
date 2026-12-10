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