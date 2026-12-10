**Exercise 1. Input, CSV File Handling and Introduction to Dictionary**

**Objective**

The objective of this exercise is to practice collecting data using keyboard input, creating and reading CSV files, displaying tabular data, and performing basic operations with Python dictionaries.

Students will create a climate dataset for several cities, save the data to a CSV file, read the file, and convert the data into a Python dictionary.

**Part 1. Entering City Climate Data**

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

**Part 2. Creating a CSV File**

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

**Part 3. Reading and Displaying CSV Data**

Read the information from cities.csv.

**Requirements:**

1. Open the file using read mode.
2. Use csv.reader to read the file.
3. Read and display the column headings.
4. Display the city information in a formatted table.
5. Display the total number of cities.
6. Calculate and display the average temperature of all cities.

**Part 4. Converting CSV Data into a Dictionary**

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

**Part 5. Basic Dictionary Operations**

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

**Part 6. Sorting Dictionary Data**

Use the sorted() function to sort the city information.

**Requirements:**

1. Sort cities by temperature in ascending order.
2. Sort cities by temperature in descending order.
3. Sort cities by annual rainfall in descending order.
4. Sort cities by sunshine duration in ascending order.
5. Display the city name and the corresponding value after each sorting operation.

Hint: Use a lambda expression to access the required value in the inner dictionary.

**Part 7. Writing Dictionary Data to a New CSV File**

Write the updated cities dictionary to a new CSV file named cities_output.csv.

**Requirements:**

1. Write the column headings.
2. Write all city information, including any updated values.
3. Use the csv.writer method.
4. Open cities_output.csv and check its contents.

**Part 8. Summary**

Answer the following questions:

1. What is the purpose of the input() function?
2. What is the difference between a CSV row and a dictionary item?
3. Why must numerical values be converted when reading data from a CSV file?
4. How can CSV data be converted into a dictionary?
5. How can a value be accessed in a dictionary?
6. What are the purposes of the keys() and items() methods?
7. How can dictionary data be sorted according to a value stored in an inner dictionary?

**Exercise 2. Creating and Manipulating Python Dictionaries**

**Objectives**

After completing this exercise, students will be able to:

- Understand the structure of a Python Dictionary.
- Create a Dictionary from data read from a CSV file.
- Access, add, modify, and delete Dictionary elements.
- Traverse and search for Dictionary elements.
- Apply filtering, statistical calculations, and sorting to Dictionary data.

**Part 1. Creating a Dictionary from a CSV File**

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

**Part 2. Accessing Dictionary Elements**

Perform the following operations on the city Dictionary:

1. Access each value using its key.
2. Access values using the get() method.
3. Check whether a specific key exists using the in operator.
4. Try accessing a key that does not exist. Compare the behavior of \[\] and get().
5. Display all keys and values using keys() and values().

**Part 3. Adding and Modifying Dictionary Elements**

Perform the following operations:

1. Add two new elements:
   - population: Population of the city.
   - area: Area of the city (km²).
2. Modify the temperature and humidity values.
3. Use the update() method to add or modify multiple elements.
4. Display the Dictionary after each operation.

**Part 4. Deleting Dictionary Elements**

Perform the following operations:

1. Delete the area element using del.
2. Delete the population element using pop().
3. Create a temporary Dictionary and remove all its elements using clear().
4. Explain the differences between del, pop(), and clear().

**Part 5. Traversing and Displaying Dictionary Data**

Perform the following operations:

1. Traverse the Dictionary using a for loop.
2. Display all keys and values using items().
3. Display the Dictionary data in a formatted table.
4. Count and display the total number of elements.

**Part 6. Working with Monthly Temperature Data**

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

**Part 7. Searching and Filtering Dictionary Data**

Use the monthly_temperature Dictionary to perform the following tasks:

1. Find all months with temperatures higher than 25°C.
2. Find all months with temperatures lower than 20°C.
3. Allow the user to enter a temperature threshold and display all months whose temperatures exceed that threshold.
4. Display a suitable message if no month satisfies the search condition.
5. Count the number of months with temperatures higher than the annual average temperature.

**Part 8. Questions**

1. What is a Dictionary in Python?
2. How is a Dictionary different from a List?
3. Can two elements in a Dictionary have the same key?
4. What is the difference between accessing an element using \[\] and get()?
5. What is the difference between keys(), values(), and items()?
6. What is the difference between del, pop(), and clear()?
7. How can a Dictionary be sorted by its values?
8. What are the advantages of using a Dictionary to store and process data?

**Exercise 3. Working with Nested Dictionaries**

**Objectives**

After completing this exercise, students will be able to:

- Understand and create Nested Dictionaries in Python.
- Store information about multiple cities using nested data structures.
- Access and modify elements at different dictionary levels.
- Add and delete cities and their corresponding information.
- Traverse, search, filter, and sort Nested Dictionary data.
- Perform basic statistical analysis using Nested Dictionaries.

**Part 1. Creating a Nested Dictionary**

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

**Part 2. Accessing Nested Dictionary Elements**

Use climate_data to perform the following operations:

1. Display the information of a selected city.
2. Access the temperature, rainfall, sunshine, and humidity of a selected city.
3. Access elements using two levels of keys.
4. Check whether a specified city exists in the outer Dictionary.
5. Check whether a specified parameter exists in the inner Dictionary.
6. Use get() to safely access a selected parameter.
7. Display the information of all cities.

**Part 3. Adding and Modifying Nested Dictionary Elements**

Perform the following operations:

1. Add a new city with its climate information.
2. Add a new parameter named wind_speed to a selected city.
3. Modify the temperature and rainfall of a selected city.
4. Use update() to add or modify multiple parameters of a city.
5. Display the Nested Dictionary after each operation.

**Part 4. Deleting Nested Dictionary Elements**

Perform the following operations:

1. Delete the wind_speed parameter from a selected city.
2. Delete a selected climate parameter using pop().
3. Delete an entire city from climate_data.
4. Display the Nested Dictionary after each operation.
5. Explain the difference between deleting an inner element and deleting an entire city.

**Part 5. Traversing and Displaying Nested Dictionary Data**

Perform the following operations:

1. Use nested for loops to traverse all cities and their climate parameters.
2. Use keys() and items() to access Dictionary elements.
3. Display the information of all cities in a formatted table.
4. Count and display the total number of cities.
5. Count and display the total number of climate parameters for each city.

**Part 6. Searching and Filtering Nested Dictionary Data**

Perform the following operations:

1. Find all cities with an average annual temperature higher than 26°C.
2. Find all cities with annual rainfall greater than 2,000 mm.
3. Find all cities with average humidity lower than 80%.
4. Allow the user to enter a temperature threshold and display cities whose temperatures exceed that threshold.
5. Find the city with the highest average annual temperature.
6. Find the city with the lowest annual rainfall.
7. Display a suitable message if no city satisfies a search condition.

**Part 7. Statistical Analysis and Sorting**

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

**Part 8. Questions**

1. What is a Nested Dictionary?
2. How is a Nested Dictionary different from a normal Dictionary?
3. How can you access an element inside a Nested Dictionary?
4. How can you add a new key-value pair to an inner Dictionary?
5. How can you delete an entire city from a Nested Dictionary?
6. How can nested for loops be used to traverse a Nested Dictionary?
7. How can you sort a Nested Dictionary by a specific parameter?
8. What are the advantages of using Nested Dictionaries to organize data?