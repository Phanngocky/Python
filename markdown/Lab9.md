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