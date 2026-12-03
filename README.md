# ExpenseAnalyzer

**ExpenseAnalyzer** is a Python project designed to analyze personal expenses and generate useful financial statistics.

The goal of this project is to provide a simple way to understand spending habits by organizing expenses into categories and extracting relevant information.

## Features

ExpenseAnalyzer currently includes six main features:

| Feature | Description |
|---|---|
| Total Expenses | Calculates the total amount of all recorded expenses |
| Category Analysis | Calculates the total amount spent in each category |
| Most Expensive Category | Identifies the category with the highest total spending |
| Average Expense | Calculates the average amount of an individual expense |
| Expense Ranking | Sorts all expenses from highest to lowest amount |
| Extreme Expenses | Identifies the highest and lowest individual expenses |

## How It Works

Expenses are currently stored in a nested Python dictionary.

Each main key represents an expense category, while its nested dictionary contains individual expenses and their amounts.

Example:

```python
data = {
    "Food": {
        "Groceries": 45,
        "Restaurant": 28
    },
    "Entertainment": {
        "Cinema": 14,
        "Video Game": 49
    }
}
```

The program uses dedicated functions to process this data and calculate the requested statistics.

## Technologies Used

This project is built using Python 3 and its built-in features.

No external libraries are required.

## Project Structure

```text
ExpenseAnalyzer/
│
├── main.py       # Contains the expense analysis functions
├── test.py       # Contains automated tests
├── README.md     # Project documentation
└── .gitignore    # Git ignored files
```

## Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/LouisBergeUCL/ExpenseAnalyzer.git
```

### 2. Navigate to the project directory

```bash
cd ExpenseAnalyzer
```

### 3. Run the tests

```bash
python test.py
```

If all tests pass, the following message will be displayed:

```text
All tests passed !
```

## Testing

The project includes a separate test file (`test.py`) to verify the behavior of each analysis function.

Tests use Python's built-in `assert` statement to compare actual results with expected values.

This helps detect errors and ensures that the functions behave as intended.

## Project Status

**Version 1.0 — Initial Development**

ExpenseAnalyzer is currently a learning project and is still under development.

Future improvements may include reading expenses from external files, generating reports and adding new analysis features.

---

*Developed as a personal Python learning project.*