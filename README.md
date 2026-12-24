
# CSV Data Cleaning Using Python

A beginner-friendly data cleaning project using Python and Pandas.

## Features
- Detect missing values
- Remove duplicate records
- Fill missing ages using mean
- Fill missing salaries using median
- Replace missing cities with "Unknown"
- Export and validate cleaned data

## Technologies Used
- Python
- Pandas

## Project Files
- `employees.csv` - Original sample dataset
- `cleaning.py` - Data cleaning script
- `cleaned_employees.csv` - Cleaned dataset

## How to Run

1. Install Pandas: `pip install pandas`
2. Run the script: `python cleaning.py`

## Author
Ajay Marisetti


## Challenges and Solutions

### Problem
The dataset contained missing values in the Age, Salary and City columns.

### Solution
I used Pandas to identify and handle missing values before exporting the cleaned dataset.

### What I Learned
- Identifying missing values using Pandas.
- Handling missing numerical and categorical data.
- Validating data after cleaning.
- Exporting cleaned data into a CSV file.

## 📊 Employee Salary Visualization

The following chart compares employee salaries using
Matplotlib and the cleaned dataset.

![Employee Salary Analysis](employee_salary.png)

## 📈 Key Insights

| Metric | Value |
|--------|-------|
| Total Employees | 4 |
| Highest Salary | ₹40,000 |
| Lowest Salary | ₹30,000 |
| Average Salary | ₹35,000 |
| Total Salary | ₹1,40,000 |

Note: One missing salary was filled during data cleaning.

## Technologies Used

- Python
- Pandas
- Matplotlib
