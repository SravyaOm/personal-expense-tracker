# Personal Expense Tracker CLI

A feature-rich, command-line application for tracking personal expenses, built in Python. This project was completed as an assignment for the internship application at Evaao.

Submitted by: Vuddagiri Om Sravya

## Description

This tool allows users to efficiently add, view, update, and delete their daily expenses. All data is saved locally in simple text files (`expenses.csv`, `categories.txt`), making the application portable and easy to use without any database setup. It includes advanced features like dynamic category management and date-range filtering to provide a comprehensive user experience.

## Features

- **Add, Update, & Delete Expenses**: Standard CRUD operations for managing expense records.
- **Persistent Storage**: Data is saved locally, so records are never lost between sessions.
- **Dynamic Category Management**: Users can add their own custom spending categories.
- **Advanced Viewing & Filtering**:
    - View all expenses in a clean, formatted table.
    - Filter expenses by a specific category.
    - Filter expenses by month (e.g., `2025-10`).
    - Filter expenses by a custom date range (e.g., `2025-10-01` to `2025-10-04`).
- **Summary Reports**:
    - View total spending across all records.
    - Get a spending breakdown grouped by category.
    - Get a spending breakdown grouped by month.
- **User-Friendly CLI**: An easy-to-navigate menu system with clear prompts and error handling.

## Requirements

- Python 3.x

This script uses only standard Python libraries, so no external packages need to be installed.

## How to Run

1.  **Ensure Python is installed.** You can check by running `python --version` or `python3 --version` in your terminal.

2.  **Save the project files.** Place `tracker.py` in a dedicated folder.

3.  **Open a terminal or command prompt.**

4.  **Navigate to the project folder.** Use the `cd` command. For example:
    ```bash
    cd Desktop/EvaaoProject
    ```

5.  **Run the application.** Execute the following command:
    ```bash
    python tracker.py
    ```
    *(On some systems, you may need to use `python3 tracker.py`)*

6.  **Follow the on-screen menu** to manage your expenses. The data files (`expenses.csv`, `categories.txt`) will be created automatically.