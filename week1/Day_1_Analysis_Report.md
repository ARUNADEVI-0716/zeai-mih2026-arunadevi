# Day 1 – Python and Data Handling

## 1. Objective

The objective of Day 1 was to understand Python fundamentals and learn how to handle, process, clean and validate data using Python and Pandas.

## 2. Concepts Learned

### Python Fundamentals

- Understood the usage of variables, data types, lists and dictionaries.
- Learned how conditional statements, loops and functions help automate data-processing tasks.
- Understood how to organize and execute Python code using Jupyter Notebook.

### Data Handling Using Pandas

- Learned how to read CSV files using `pd.read_csv()`.
- Understood the structure and purpose of Pandas DataFrames.
- Explored datasets using functions such as `head()`, `info()` and `describe()`.
- Learned how to inspect column names, data types and missing values.

### Data Cleaning and Validation

- Identified missing and invalid values in the dataset.
- Understood the importance of validating data before further processing.
- Learned how to handle inconsistent data and convert values into appropriate data types.
- Understood why missing values should not be replaced with arbitrary values without verification.

### Exception Handling

Learned how to handle runtime errors using `try` and `except` blocks.

Practically tested the following scenarios:

- Missing filename.
- Nonnumeric count.
- Missing file.

Understood how to display meaningful error messages along with the affected row or file path. This helped me understand how exception handling improves the reliability of data-processing applications.

### Descriptive Statistics

Explored the `describe()` function in Pandas.

The function accepts a DataFrame or Series and generates a statistical summary containing:

- Count
- Mean
- Standard deviation
- Minimum value
- 25th percentile
- Median (50th percentile)
- 75th percentile
- Maximum value

I understood how these statistics provide an initial understanding of numerical data and help identify potential data-quality issues.

### File Handling

- Learned how to work with file and directory paths.
- Read and processed CSV files.
- Exported cleaned data into a new CSV file.
- Understood the importance of maintaining separate folders for practice notebooks and generated outputs.

## 3. Practical Implementation

During the practical session, I completed the Python and data-handling exercises using Jupyter Notebook. I inspected the provided dataset, identified data-quality issues, performed cleaning and validation, and generated a cleaned dataset.

I also tested different invalid-input scenarios and implemented exception handling to identify and report errors appropriately.

The cleaned dataset and documented decisions were saved for further statistical analysis on Day 2.

## 4. Tools and Technologies Used

- Python 3.11
- Pandas
- JupyterLab
- Python Virtual Environment
- CSV and Markdown files

## 5. Key Observations

- Raw data may contain missing, inconsistent or invalid values.
- Data validation is necessary before performing statistical analysis or training machine learning models.
- Exception handling helps prevent unexpected program failures.
- Descriptive statistics provide useful insights into the structure and distribution of data.
- Maintaining organized and reproducible workflows makes future data-processing tasks easier.

## 6. Learning Outcome

By the end of Day 1, I gained practical experience in Python-based data handling, data cleaning, validation, exception handling and file operations.

I understood that preparing reliable and structured data is an essential step in any data science or machine learning workflow. The practical exercises also helped me understand how to handle real-world data-quality issues systematically.

## 7. Conclusion

Day 1 provided a foundation for working with datasets using Python and Pandas. The cleaned dataset generated during this session serves as the input for the upcoming statistical analysis, data visualization and machine learning tasks.
