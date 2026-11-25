# Day 2 – Statistics and Exploration

## 1. Objective

The objective of Day 2 was to understand basic statistical concepts, explore the cleaned dataset generated on Day 1, visualize data distributions and relationships, and prepare a feature plan for future machine learning tasks.

## 2. Concepts Learned

### Descriptive Statistics

Learned how to summarize numerical data using the following statistical measures:

- Mean
- Median
- Minimum and maximum
- Range
- Valid and missing value counts

Performed statistical analysis on the document page counts and obtained the following results:

| Statistical Measure | Result |
|---|---:|
| Total records | 12 |
| Valid records | 10 |
| Missing records | 2 |
| Mean | 4.1 |
| Median | 3.5 |
| Minimum | 1 |
| Maximum | 8 |
| Range | 7 |

I manually verified the mean and median and confirmed that they matched the results generated using Pandas.

I also understood that Pandas excludes missing values by default when calculating the mean and median.

### Proportion Calculation and Comparison

Learned how to calculate proportions and percentages to compare data-quality issues across different groups.

The missing page counts were analyzed for the overall dataset and individual document categories.

| Group | Missing Records | Total Records | Percentage |
|---|---:|---:|---:|
| Whole sample | 2 | 12 | 16.7% |
| Policy | 2 | 4 | 50.0% |
| Guide | 0 | 4 | 0.0% |

The analysis showed that all missing page counts belonged to the Policy category.

I understood that group-wise analysis can reveal data-quality issues that may not be clearly visible when analyzing the entire dataset.

However, conclusions from a small dataset should not be generalized without further evidence.

### Data Visualization

Learned how to visualize numerical data using Matplotlib and Pandas.

**Histogram:**

- Created a histogram to visualize the distribution of document page counts.
- Used 10 valid observations and excluded two missing values.
- Observed that 2-page and 3-page documents occurred most frequently.
- Verified the histogram bar against the source dataset.

**Scatter Plot:**

- Created a scatter plot to understand the relationship between word count and line count.
- Observed a positive relationship between the two variables.
- Understood that documents containing more words generally contain more lines.
- Used the source dataset to verify plotted values.

I also learned the importance of providing meaningful chart titles, axis labels, measurement units, captions and plotted row counts.

### Impact of Extreme Values

Explored how extreme values influence statistical measures using two sample datasets.

| Dataset | Mean |
|---|---:|
| [2, 4, 6] | 4 |
| [2, 4, 60] | 22 |

Replacing a single value with an extreme value increased the mean significantly.

This helped me understand that the mean is sensitive to outliers. I also learned that suspicious values should be verified against the original source before being corrected or removed.

### Missing-Value Analysis

Identified two unresolved missing page counts in the Policy category.

Understood that missing values should not be filled with arbitrary values without proper justification.

For future machine learning tasks, I learned that missing-value imputation parameters, such as the median, should be calculated using only the training dataset to prevent data leakage.

### Feature Selection and Planning

Prepared a feature plan for predicting document categories using numerical text characteristics.

**Prediction target:**

- Document type: Guide, Invoice or Policy.

**Candidate input features:**

- Words per document.
- Lines per document.

Learned the importance of selecting features that are available at prediction time and obtaining target labels from an independent, reliable source.

### Data Leakage

Understood that data leakage occurs when a machine learning model receives information that would not legitimately be available at prediction time or during training.

Identified the filename as a potential source of data leakage because it may directly reveal the document category.

Therefore, the filename was excluded from the proposed input features.

I also understood why the target column must not be included as an input feature and why preprocessing parameters should be learned only from training data.

## 3. Practical Implementation

During the practical session, I:

- Loaded the cleaned dataset generated on Day 1.
- Calculated descriptive statistics.
- Manually verified statistical calculations.
- Compared overall and group-wise proportions.
- Generated a histogram and scatter plot.
- Verified chart observations against the source dataset.
- Analyzed the impact of extreme values.
- Identified unresolved missing values.
- Prepared a feature plan for future machine learning tasks.

## 4. Generated Outputs

| File | Description |
|---|---|
| `analysis.ipynb` | Executed notebook containing statistical analysis and practical exercises |
| `summary.csv` | Generated descriptive statistical summary |
| `page_distribution.png` | Histogram of document page counts |
| `words_and_lines.png` | Scatter plot showing the relationship between words and lines |
| `features.md` | Feature selection and machine learning preparation plan |

## 5. Tools and Technologies Used

- Python 3.11
- Pandas
- Matplotlib
- JupyterLab
- CSV and Markdown files

## 6. Key Observations

- Missing values can influence statistical calculations.
- Group-wise analysis helps identify specific data-quality issues.
- Extreme values can significantly affect the mean.
- Data visualization makes distributions and relationships easier to understand.
- Feature selection plays an important role in machine learning.
- Data leakage must be prevented during feature selection and preprocessing.
- A small dataset may not be sufficient for reliable machine learning evaluation.

## 7. Learning Outcome

By the end of Day 2, I gained practical experience in descriptive statistics, exploratory data analysis, data visualization and feature planning.

I understood how statistical analysis helps identify patterns, relationships and data-quality issues before building a machine learning model.

The exercises also helped me understand the importance of validating results, selecting appropriate features and preventing data leakage.

## 8. Conclusion

Day 2 helped me understand how cleaned data can be transformed into meaningful insights through statistical analysis and visualization. It also introduced the essential preparation steps required before developing a machine learning model.

The knowledge gained during this session will be useful for the upcoming machine learning and model evaluation tasks.
