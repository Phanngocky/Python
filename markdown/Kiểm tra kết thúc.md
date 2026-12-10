FINAL PROJECT

Environmental Sensor Data Processing and Visualization

1\. Introduction

In this project, students will develop a Python application for generating, processing, analyzing, and visualizing environmental sensor data collected from a rectangular study area.

The study area contains 12 environmental monitoring stations. Each station records environmental measurements over 30 consecutive days.

Students will progressively develop their applications through five versions (V1–V5). Each version builds upon the previous one and introduces additional programming, data-processing, statistical-analysis, and visualization techniques.

**This is an individual project.** Each student must independently implement, test, and submit all five versions.

2\. Project Data and General Requirements

Unlike a conventional assignment with instructor-provided datasets, students must generate their own input data files using Python.

All students must follow the same data structure, number of stations, number of measurement days, and allowed value ranges to ensure consistency.

2.1. Study Area and Monitoring Stations

The study area is represented by a rectangular coordinate system.

- Horizontal coordinate (X): 1–20.
- Vertical coordinate (Y): 1–20.
- Number of monitoring stations: 12.
- Station identifiers: ST01–ST12.

Students must write Python code to generate a CSV file named stations.csv with the following structure:

| **Field**    | **Description**               |
| ------------ | ----------------------------- |
| `Station_ID` | Monitoring station identifier |
| `X`          | Horizontal coordinate         |
| `Y`          | Vertical coordinate           |

Requirements:

- Generate exactly 12 monitoring stations.
- Each station must have a unique identifier.
- X and Y coordinates must be integers from 1 to 20.
- No two stations may occupy the same coordinate (X, Y).
- Save the generated data in stations.csv.
- The program must generate the station data automatically; students must not manually enter all records into the CSV file.

2.2. Environmental Measurement Data

Students must generate environmental measurement data for all 12 monitoring stations over 30 consecutive days.

Each station must have one measurement record per day, resulting in:

\[  
12 \\times 30 = 360 \\text{ records}  
\]

Students must create a CSV file named environment.csv with the following fields:

| **Field**     | **Description**               | **Allowed range** |
| ------------- | ----------------------------- | ----------------- |
| `Station_ID`  | Monitoring station identifier | ST01–ST12         |
| `Day`         | Measurement day               | 1–30              |
| `Temperature` | Temperature (°C)              | 20–40             |
| `Humidity`    | Relative humidity (%RH)       | 30–100            |
| `Pressure`    | Atmospheric pressure (hPa)    | 980–1030          |
| `Light`       | Light intensity (lux)         | 0–100000          |

Requirements:

- Generate exactly 360 records.
- Each station must have 30 records, corresponding to days 1–30.
- Each (Station_ID, Day) pair must be unique.
- All measurement values must fall within the specified ranges.
- Measurement values should vary across stations and days.
- Use appropriate numeric data types.
- Save the generated data in environment.csv.
- Do not manually type all 360 records into the CSV file.

Students may use random number generation or other appropriate methods. If random generation is used, a fixed random seed must be specified and documented to make the results reproducible.

2.3. Data Validation

Before proceeding with data analysis, students must check that:

- Both CSV files have the required columns.
- The number of stations is exactly 12.
- The number of environmental records is exactly 360.
- Each station has exactly 30 measurement records.
- There are no duplicate station-day combinations.
- All coordinates and environmental measurements are within the specified ranges.

3\. Project Development

The project consists of five versions. Students must implement all versions in the specified order.

V1 – Data Generation, Loading, and Statistical Analysis

**Objective:** Practice Python data structures, file handling, CSV processing, and basic statistical calculations.

Requirements:

1. Generate stations.csv and environment.csv according to Section 2.
2. Read the generated CSV files using Python.
3. Convert data into appropriate Python data types and organize them using lists, dictionaries, or other suitable data structures.
4. Display the list of available monitoring stations.
5. Allow the user to select a monitoring station.
6. Allow the user to select one environmental parameter:
   - Temperature
   - Humidity
   - Pressure
   - Light
7. Display the 30 daily measurement values for the selected station and parameter.
8. Calculate and display:
   - Average value.
   - Minimum value and corresponding day.
   - Maximum value and corresponding day.
9. Allow users to perform multiple queries without restarting the program.
10. Validate user input and handle invalid selections appropriately.

V2 – Data Processing and Result Storage

**Objective:** Extend the environmental dataset and practice data filtering, sorting, searching, and file output.

Requirements:

1. Read the original environment.csv generated in V1.
2. Add a new environmental parameter named Wind_Speed (m/s).
3. Generate one wind-speed value for each of the 360 records.
4. Wind-speed values must be within the range of 0–15 m/s, with one decimal place.
5. Values should vary across stations and days.
6. Save the extended dataset as environment_extended.csv.
7. Do not overwrite the original environment.csv.
8. Implement the following data-processing functions:
   - Search records by station ID.
   - Select records by a specific day or a day range.
   - Filter records according to a selected parameter and condition.
   - Sort records in ascending or descending order.
   - Calculate the average value of a selected parameter for each station.
   - Rank stations based on their average values.
   - Count the number of records satisfying a given condition.
9. Allow users to save selected results to a text file named analysis_report.txt.
10. If the output file already exists, allow the user to choose whether to overwrite or append the results.
11. Validate the generated wind-speed values and the extended dataset.

V3 – Single-Station Data Visualization

**Objective:** Practice data visualization using Matplotlib.

Requirements:

1. Read environment_extended.csv.
2. Allow the user to select one monitoring station.
3. Allow the user to select one of the five environmental parameters:
   - Temperature
   - Humidity
   - Pressure
   - Light
   - Wind_Speed
4. Plot the 30 daily measurement values using a line plot.
5. Use scatter markers to highlight individual measurements.
6. Include an appropriate chart title, axis labels, units, and legend where appropriate.
7. Use annotate() to identify the minimum and maximum values and their corresponding days.
8. Display the chart using Matplotlib.

V4 – Multi-Station Data Comparison

**Objective:** Compare environmental measurements across multiple monitoring stations.

Requirements:

1. Read environment_extended.csv.
2. Allow the user to select one environmental parameter.
3. Allow the user to select between 2 and 4 monitoring stations.
4. Plot the daily measurements of the selected parameter for all selected stations on the same line chart.
5. Use different colors, line styles, or markers to distinguish stations.
6. Include an appropriate chart title, axis labels, units, and legend.
7. Create a bar chart comparing the 30-day average values of the selected parameter among the selected stations.
8. Use subplots() to display at least two environmental parameters in separate subplots for comparison.
9. If the user selects more than four stations, display a warning and request a valid selection.

**Note:** The maximum of four stations applies only to the comparison charts in V4. It does not apply to the station map in V5.

V5 – Integrated Environmental Monitoring Application

**Objective:** Integrate data generation, processing, statistical analysis, and visualization into a complete Python application.

Requirements:

1. Integrate the data-generation functions developed in V1.
2. Integrate data loading, searching, filtering, sorting, statistical analysis, and result storage from V1 and V2.
3. Integrate single-station visualization from V3.
4. Integrate multi-station comparison from V4.
5. Provide multi-parameter visualization using subplots().
6. Allow users to select monitoring stations and measurement periods.
7. Display all 12 monitoring stations on the supplied study-area map:
   - Use imshow() to display the background map.
   - Use scatter() to display station locations.
   - Use text() to display station identifiers.
   - Use annotate() to highlight the station with the highest 30-day average Temperature.
8. Read station coordinates from stations.csv. Do not hardcode station coordinates in the plotting functions.
9. Ensure that the station locations are correctly aligned with the coordinate grid and background map.
10. Organize the application using functions and a menu-driven interface.
11. Avoid unnecessary code duplication by reusing functions developed in previous versions.

4\. Programming Requirements

The following requirements apply throughout the project:

- Use Python for all data generation, processing, analysis, and visualization tasks.
- Use CSV files for structured data storage.
- Use functions to organize the program into logical tasks.
- Use appropriate Python data structures.
- Validate user input and generated data.
- Handle common file and data-processing errors.
- Use Matplotlib for visualization.
- Include comments to explain important parts of the source code.
- Keep the program organized, readable, and easy to maintain.

5\. Submission Requirements

This is an individual assignment. Each student must submit all five versions of the Python program.

5.1. Required Files

Each student must submit the following files:

| **File**                      | **Description**                       |
| ----------------------------- | ------------------------------------- |
| `Final_FullName_version_1.py` | V1 program                            |
| `Final_FullName_version_2.py` | V2 program                            |
| `Final_FullName_version_3.py` | V3 program                            |
| `Final_FullName_version_4.py` | V4 program                            |
| `Final_FullName_version_5.py` | V5 program                            |
| `stations.csv`                | Generated station data                |
| `environment.csv`             | Generated original environmental data |
| `environment_extended.csv`    | Extended dataset including Wind_Speed |
| `analysis_report.txt`         | Generated analysis results            |
| `Project_Report.pdf`          | Individual project report             |

The instructor will provide the background map resources required for V5. Students must include these resources in their project folder when submitting the program.

5.2. File Naming Convention

Replace FullName with your full name without spaces or Vietnamese diacritics.

Example:

- Final_NguyenVanAn_version_1.py
- Final_NguyenVanAn_version_2.py
- Final_NguyenVanAn_version_3.py
- Final_NguyenVanAn_version_4.py
- Final_NguyenVanAn_version_5.py

5.3. Suggested Folder Structure

```
Final_FullName/
│
├── Final_FullName_version_1.py
├── Final_FullName_version_2.py
├── Final_FullName_version_3.py
├── Final_FullName_version_4.py
├── Final_FullName_version_5.py
│
├── stations.csv
├── environment.csv
├── environment_extended.csv
│
├── study_area_map.png
├── study_area_grid.png
│
├── reports/
│   └── analysis_report.txt
│
├── figures/
│   └── generated_plots.png
│
└── Project_Report.pdf
```

Each Python version must be executable independently and must include the functions required for that version.

6\. Individual Project Report

Each student must prepare and submit an individual Project Report in PDF format.

The report should describe:

1. The overall project and its objectives.
2. The data-generation method and validation process.
3. The main functions implemented in each version.
4. The data-processing and statistical-analysis methods.
5. The visualization results.
6. Difficulties encountered and how they were addressed.
7. The student's assessment of the project and the knowledge gained.

Students should include relevant screenshots of program execution and generated charts.

7\. Academic Integrity

This is an individual project. Each student must independently develop, test, and explain their submitted programs.

Students may refer to course materials and other learning resources. However, the submitted source code, generated data, analysis results, visualizations, and project report must represent their own work.

The instructor may ask students to explain selected functions or demonstrate their programs during evaluation.