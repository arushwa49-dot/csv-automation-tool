# CSV Automation & Data Cleaning Tool

A Python-based data cleaning tool built with Pandas.

This project automates common CSV cleaning tasks and exports cleaned data into Excel files.

## Features

- Load CSV files dynamically.
- Detect duplicate records.
- Remove duplicate rows.
- Identify missing values.
- Remove rows with missing email addresses.
- Validate required columns.
- Convert invalid Age values into missing values.
- Export cleaned data to Excel.
- Generate cleaning reports.
- Record program activity using logging.
- Prevent accidental overwriting of existing files.

## Technologies Used

- Python
- Pandas
- OpenPyXL
- Logging
- OS module
- Datetime module

## Requirements

Install the required libraries:

```bash
pip install pandas openpyxl
```

## How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Install the required libraries.
4. Run the program:

```bash
python main.py
```

5. Enter the CSV filename when prompted.
6. Enter the desired Excel output filename.

## Project Purpose

This project demonstrates practical Python skills in data cleaning, CSV processing, error handling, file management, and Excel automation.