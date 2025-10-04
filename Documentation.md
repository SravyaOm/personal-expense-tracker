# Documentation: Personal Expense Tracker

This document outlines the design choices, architecture, and assumptions for the Personal Expense Tracker application.

## 1. Design and Architecture

-   **Language**: **Python 3** was chosen for its readability, simplicity, and powerful standard library. This allowed for the rapid development of a robust CLI application without requiring any external dependencies, making it easy for anyone to run.

-   **Data Storage**: The application uses a flat-file storage system for maximum portability and simplicity:
    -   `expenses.csv`: A **CSV (Comma-Separated Values) file** stores the core expense data. This format is human-readable, universally compatible, and easily managed with Python's built-in `csv` module.
    -   `categories.txt`: A simple **text file** stores the user-defined categories, with one category per line. This provides a simple persistence layer for user customizations.
    -   This serverless approach means the application requires no database setup and can be run on any machine with only Python installed.

-   **Application Structure**: The `tracker.py` script is logically organized into sections for clarity and maintainability:
    1.  **Configuration**: Global constants for filenames and default settings.
    2.  **Utility & Initialization**: Helper functions like `clear_screen()` and `initialize_files()` that handle setup and user experience.
    3.  **Category Management**: A dedicated set of functions for loading, saving, and managing custom categories, separating this logic from expense tracking.
    4.  **Core Data Functions**: Logic for handling the `expenses.csv` file (load, save, add, find). These functions are the core of the data manipulation.
    5.  **UI & Interaction Functions**: Functions prefixed with `handle_`, `get_`, or `show_` that manage the user-facing menus, capture validated input, and display formatted output to the console.
    6.  **Main Execution Block**: The main application loop that ties all the components together and drives the user interaction.

## 2. Assumptions

-   **Date Format**: All dates are stored and expected in `YYYY-MM-DD` format. The application performs basic validation to ensure this format is followed during data entry and filtering.
-   **Numerical Inputs**: The expense `Amount` is assumed to be a positive floating-point number. User input is validated to enforce this and prevent erroneous data.
-   **Unique IDs**: Each expense is given a unique, auto-incrementing integer ID for easy updating and deletion. The next available ID is calculated as `max(existing_ids) + 1`.
-   **Environment**: The script is designed to be run in a standard command-line (terminal) environment. All input and output operations are text-based.

## 3. Sample Inputs and Outputs

### Adding a New Expense

**Input Flow:**
Enter your choice: 1
--- Add New Expense ---
Enter date (YYYY-MM-DD): 2025-10-04
Select a category:

Bills

Entertainment

Food

Other

Shopping

Travel
Enter category number (1-6): 3
Enter amount: 550
Enter a short note: Dinner at a restaurant

**Output:**
 Expense added successfully!


### Filtering Expenses by Date Range

**Input Flow:**
Enter your choice: 2
--- View/Filter Expenses ---
...
4. Filter by Date Range (NEW)
...
Enter your choice: 4
Enter start date (YYYY-MM-DD): 2025-10-01
Enter end date (YYYY-MM-DD): 2025-10-04

**Output:**
--- Expenses from 2025-10-01 to 2025-10-04 --- ID | Date | Category | Amount | Note
1  | 2025-10-02 | Bills    | 700.50 | Internet Bill
2  | 2025-10-04 | Food     | 550.00 | Dinner at a restaurant