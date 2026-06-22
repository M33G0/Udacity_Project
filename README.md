# Explore US Bikeshare Data

## Project Overview
In this project, Python is used to explore data related to bike share systems for three major cities in the United States—Chicago, New York City, and Washington. The project involves writing a script to import the data and answer interesting questions about it by computing descriptive statistics. An interactive terminal environment takes user inputs to filter the dataset by city, month, and day of the week to deliver a dynamic analysis.

## Dataset Description
The data is provided by [Motivate](https://www.motivateco.com/), a bike share system provider for many major cities in the United States. The datasets cover the first six months of 2017 and contain six core columns:
* **Start Time** (e.g., 2017-01-01 00:07:57)
* **End Time** (e.g., 2017-01-01 00:20:53)
* **Trip Duration** (in seconds - e.g., 776)
* **Start Station** (e.g., Broadway & Barry Ave)
* **End Station** (e.g., Sedgwick St & North Ave)
* **User Type** (Subscriber or Customer)

*Note: New York City and Chicago datasets also include **Gender** and **Birth Year** columns.*

## Statistics Computed
The script answers questions regarding the following categories:
1. **Popular times of travel:** Most common month, day of week, and hour of day.
2. **Popular stations and trip:** Most common start station, end station, and most frequent combination of start and end station trips.
3. **Trip duration:** Total travel time and average travel time.
4. **User info:** Counts of each user type, counts of each gender (where available), and earliest, most recent, and most common birth years (where available).

## Requirements
* Python 3.x
* Pandas
* NumPy

## How to Run
Ensure you have the required city CSV files (`chicago.csv`, `new_york_city.csv`, `washington.csv`) in the same directory as the script, then execute:
```bash
python uc_project_1.py
