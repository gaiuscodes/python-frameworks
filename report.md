# COVID-19 Metadata Analysis Report

## 1. Data Loading and Exploration

- Loaded dataset: `metadata.csv`
- Shape: 1,056,660 rows × 19 columns
- Columns inspected for data types and missing values
- Generated summary statistics for numeric fields

## 2. Data Cleaning

- Identified and handled missing data
- Removed or filled missing values in key fields
- Saved a cleaned version of the dataset

## 3. Data Preparation

- Converted publication dates to datetime format
- Extracted year from publication date
- Added computed fields (e.g., abstract word count)

## 4. Basic Analysis

- Counted papers by publication year
- Identified top journals for COVID-19 research
- Extracted frequent words from titles

## 5. Visualization

- Publications trend over time
- Bar chart of top publishing journals
- Word cloud of paper titles
- Paper counts by source

## 6. Streamlit App

- Interactive dashboard built using Streamlit
- Includes dropdowns, filters, and visualizations
- Accessible locally via `http://localhost:8501`

## 7. Reflection

**Challenges:**

- Handling large CSV file (over 1M rows)
- Dealing with missing and mixed-type columns
- Installing and configuring libraries correctly

**Learning:**

- Deepened understanding of Pandas and visualization
- Learned Streamlit app structure and interactivity
- Practiced data storytelling and reporting
