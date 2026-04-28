# Day 3 Report – Data Analytics Track

# Setup Status

* Successfully configured development environment using VS Code
* Python (v3.x) installed and working with required libraries (Pandas, Matplotlib)
* Git initialized and repository connected to GitHub
* Excel used for dataset creation and preprocessing


# Task Inventory

* Created a structured dataset in Excel with columns: Name, Age, Salary, and City (30 records)
* Applied sorting (Salary: High to Low) and filtering (City-wise analysis)
* Calculated key metrics:

  * Average Salary using Excel formula
  * Total Payroll using Excel formula

* Converted Excel dataset into CSV format for further analysis
* Loaded dataset into Python using Pandas
* Performed initial data audit using:

  * `df.head()`
  * `df.info()`
  * `df.describe()`
* Checked for missing values using `df.isnull().sum()`
* Created visualizations:

  * Bar chart (Average Salary by City)
  * Histogram (Salary Distribution)
* Saved visualization outputs as image files (`.png`)
* Executed SQL queries in MySQL Workbench:

  * Created database and table
  * Inserted sample employee records
  * Retrieved and filtered data using SELECT queries


# Debugging Log

* Error 1: FileNotFoundError while loading CSV file in Python
  Solution: Verified file location and used correct file path to ensure the CSV file was accessible

* Error 2: IndentationError in Python script
  Solution: Corrected inconsistent indentation and ensured proper code structure


# Key Insights (Aha Moment)

* Understood how `df.describe()` provides a quick statistical overview of the dataset
* Learned that most real-world data work involves identifying and handling missing values
* Realized that visualization (charts) helps convert raw numbers into meaningful insights

