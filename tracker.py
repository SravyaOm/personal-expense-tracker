import csv
import os
from datetime import datetime

EXPENSES_FILE = 'expenses.csv'
CATEGORIES_FILE = 'categories.txt'
# Define the fields for our CSV file
FIELDS = ['ID', 'Date', 'Category', 'Amount', 'Note']
DEFAULT_CATEGORIES = ['Food', 'Travel', 'Bills', 'Entertainment', 'Shopping', 'Other']



def clear_screen():
    """Clears the console screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def initialize_files():
    """Creates the necessary data files if they don't exist."""
    if not os.path.exists(EXPENSES_FILE):
        with open(EXPENSES_FILE, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(FIELDS)
    if not os.path.exists(CATEGORIES_FILE):
        with open(CATEGORIES_FILE, 'w') as f:
            for category in DEFAULT_CATEGORIES:
                f.write(category + '\n')



def load_categories():
    """Loads categories from the categories file."""
    if not os.path.exists(CATEGORIES_FILE):
        return DEFAULT_CATEGORIES
    with open(CATEGORIES_FILE, 'r') as f:
        categories = [line.strip() for line in f if line.strip()]
    return categories

def save_categories(categories):
    """Saves the list of categories to the file."""
    with open(CATEGORIES_FILE, 'w') as f:
        for category in sorted(categories):
            f.write(category + '\n')

def handle_manage_categories():
    """User flow for viewing and adding new categories."""
    while True:
        clear_screen()
        print("--- Manage Categories ---")
        categories = load_categories()
        print("Current Categories:", ", ".join(categories))
        print("\n1. Add a new category")
        print("2. Back to Main Menu")
        choice = input("Enter your choice: ")

        if choice == '1':
            new_cat = input("Enter the name of the new category: ").strip().title()
            if new_cat and new_cat not in categories:
                categories.append(new_cat)
                save_categories(categories)
                print(f"\n Category '{new_cat}' added successfully.")
            elif not new_cat:
                print("\n Category name cannot be empty.")
            else:
                print(f"\n Category '{new_cat}' already exists.")
            input("\nPress Enter to continue...")
        elif choice == '2':
            break
        else:
            print("\n Invalid choice.")
            input("\nPress Enter to continue...")




def load_expenses():
    """Loads all expenses from the CSV file."""
    if not os.path.exists(EXPENSES_FILE):
        return []
    try:
        with open(EXPENSES_FILE, 'r', newline='') as f:
            reader = csv.DictReader(f)
            expenses = []
            for row in reader:
                try:
                    row['Amount'] = float(row['Amount'])
                    expenses.append(row)
                except (ValueError, KeyError):
                    continue
            return expenses
    except IOError:
        return []

def save_expenses(expenses):
    """Saves the list of expenses back to the CSV file."""
    with open(EXPENSES_FILE, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(expenses)

def get_next_id(expenses):
    """Finds the next available ID."""
    if not expenses:
        return 1
    return max(int(exp['ID']) for exp in expenses) + 1

def add_expense(date, category, amount, note):
    """Adds a new expense."""
    expenses = load_expenses()
    new_expense = {
        'ID': get_next_id(expenses),
        'Date': date,
        'Category': category,
        'Amount': amount,
        'Note': note
    }
    expenses.append(new_expense)
    save_expenses(expenses)
    print("\n Expense added successfully!")

def find_expense_by_id(expenses, expense_id):
    """Finds an expense by its ID."""
    for expense in expenses:
        if int(expense['ID']) == expense_id:
            return expense
    return None



def get_new_expense_details():
    """Gets details for a new expense from the user."""
    while True:
        date_str = input("Enter date (YYYY-MM-DD): ")
        try:
            datetime.strptime(date_str, '%Y-%m-%d')
            break
        except ValueError:
            print(" Invalid date format. Please use YYYY-MM-DD.")
    
    categories = load_categories()
    print("Select a category:")
    for i, cat in enumerate(categories, 1):
        print(f"  {i}. {cat}")
    while True:
        try:
            choice = int(input(f"Enter category number (1-{len(categories)}): "))
            if 1 <= choice <= len(categories):
                category = categories[choice - 1]
                break
            else:
                print(f" Invalid choice. Please select a number between 1 and {len(categories)}.")
        except ValueError:
            print(" Invalid input. Please enter a number.")
            
    while True:
        try:
            amount = float(input("Enter amount: "))
            if amount > 0:
                break
            else:
                print(" Amount must be a positive number.")
        except ValueError:
            print(" Invalid input. Please enter a numerical value.")
            
    note = input("Enter a short note: ")
    return date_str, category, amount, note

def print_expenses(expenses, title="All Expenses"):
    """Prints a formatted table of expenses."""
    if not expenses:
        print(f"\nNo expenses found for '{title}'.")
        return
        
    print(f"\n--- {title} ---")
    printable_expenses = [{**exp, 'Amount': f"{exp['Amount']:.2f}"} for exp in expenses]
        
    headers = printable_expenses[0].keys()
    col_widths = {h: max(len(h), max(len(str(e[h])) for e in printable_expenses)) for h in headers}
    
    header_line = " | ".join(h.ljust(col_widths[h]) for h in headers)
    print(header_line)
    print("-" * len(header_line))
    
    for expense in printable_expenses:
        row_line = " | ".join(str(expense[h]).ljust(col_widths[h]) for h in headers)
        print(row_line)
    print("-" * len(header_line))

def handle_view_expenses():
    """Provides advanced options to view and filter expenses."""
    expenses = load_expenses()
    if not expenses:
        print("\nNo expenses recorded yet. Add one first!")
        return

    while True:
        print("\n--- View/Filter Expenses ---")
        print("1. View All Expenses")
        print("2. Filter by Category")
        print("3. Filter by Month (e.g., 2025-10)")
        print("4. Filter by Date Range (NEW)")
        print("5. Back to Main Menu")
        choice = input("Enter your choice: ")
        
        filtered_expenses = []
        title = ""
        
        if choice == '1':
            filtered_expenses, title = expenses, "All Expenses"
        elif choice == '2':
            categories = load_categories()
            for i, cat in enumerate(categories, 1):
                print(f"  {i}. {cat}")
            try:
                cat_choice = int(input(f"Enter category number: "))
                if 1 <= cat_choice <= len(categories):
                    category = categories[cat_choice - 1]
                    filtered_expenses = [e for e in expenses if e['Category'] == category]
                    title = f"Expenses for Category: {category}"
                else:
                    print(" Invalid category choice.")
            except ValueError:
                print(" Invalid input.")
        elif choice == '3':
            month_str = input("Enter month (YYYY-MM): ")
            filtered_expenses = [e for e in expenses if e['Date'].startswith(month_str)]
            title = f"Expenses for Month: {month_str}"
        
        elif choice == '4':
            try:
                start_date_str = input("Enter start date (YYYY-MM-DD): ")
                start_date = datetime.strptime(start_date_str, '%Y-%m-%d')
                end_date_str = input("Enter end date (YYYY-MM-DD): ")
                end_date = datetime.strptime(end_date_str, '%Y-%m-%d')
                
                filtered_expenses = [e for e in expenses if start_date <= datetime.strptime(e['Date'], '%Y-%m-%d') <= end_date]
                title = f"Expenses from {start_date_str} to {end_date_str}"
            except ValueError:
                print(" Invalid date format. Please use YYYY-MM-DD.")
        elif choice == '5':
            break
        else:
            print(" Invalid choice. Please try again.")
            
        if filtered_expenses:
            print_expenses(filtered_expenses, title)
        elif title:
            print(f"\nNo expenses found for '{title}'.")

def handle_update_expense():
    # This function remains largely the same as the previous version
    expenses = load_expenses()
    if not expenses:
        print("\nNo expenses to update.")
        return
    print_expenses(expenses)
    try:
        expense_id = int(input("\nEnter the ID of the expense to update: "))
        expense = find_expense_by_id(expenses, expense_id)
        if not expense:
            print(f"\n Error: Expense with ID {expense_id} not found.")
            return

        print("\nEnter new details. Press Enter to keep the current value.")
        
        # Update logic here (omitted for brevity, it's the same as the last version)
        new_date = input(f"Date ({expense['Date']}): ")
        if new_date: expense['Date'] = new_date
        
        new_amount_str = input(f"Amount ({expense['Amount']:.2f}): ")
        if new_amount_str: expense['Amount'] = float(new_amount_str)

        new_note = input(f"Note ({expense['Note']}): ")
        if new_note: expense['Note'] = new_note
        
        save_expenses(expenses)
        print(f"\n Expense ID {expense_id} updated successfully!")

    except ValueError:
        print("\n Invalid ID. Please enter a number.")

def handle_delete_expense():
    # This function is also the same as the previous version
    expenses = load_expenses()
    if not expenses:
        print("\nNo expenses to delete.")
        return
    print_expenses(expenses)
    try:
        expense_id = int(input("\nEnter the ID of the expense to delete: "))
        initial_count = len(expenses)
        expenses = [exp for exp in expenses if int(exp['ID']) != expense_id]
        if len(expenses) < initial_count:
            save_expenses(expenses)
            print(f"\n Expense ID {expense_id} deleted successfully!")
        else:
            print(f"\n Error: Expense with ID {expense_id} not found.")
    except ValueError:
        print("\n Invalid ID. Please enter a number.")

def show_summary_reports():
    # Same as previous version
    expenses = load_expenses()
    if not expenses:
        print("\nNo expenses recorded to generate a report.")
        return
    total_spent = sum(exp['Amount'] for exp in expenses)
    clear_screen()
    print("--- Summary Reports ---")
    print(f"Total Amount Spent: ${total_spent:.2f}\n")
    print("Spending by Category:")
    by_category = {cat: sum(e['Amount'] for e in expenses if e['Category'] == cat) for cat in load_categories()}
    for category, total in sorted(by_category.items()):
        if total > 0: print(f"  - {category:<15}: ${total:.2f}")
    print("\nSpending by Month:")
    by_month = {}
    for expense in expenses:
        month = datetime.strptime(expense['Date'], '%Y-%m-%d').strftime('%Y-%m')
        by_month[month] = by_month.get(month, 0) + expense['Amount']
    for month, total in sorted(by_month.items()):
        print(f"  - {month:<15}: ${total:.2f}")

def main():
    """Main application loop."""
    initialize_files()
    while True:
        clear_screen()
        print("===== Personal Expense Tracker =====")
        print("1. Add a new expense")
        print("2. View and filter expenses")
        print("3. Update an expense")
        print("4. Delete an expense")
        print("5. Show summary reports")
        print("6. Manage Categories (NEW)")
        print("7. Exit")
        choice = input("Enter your choice: ")
        
        actions = {
            '1': get_new_expense_details,
            '2': handle_view_expenses,
            '3': handle_update_expense,
            '4': handle_delete_expense,
            '5': show_summary_reports,
            '6': handle_manage_categories,
        }
        
        if choice == '7':
            print("\nGoodbye!")
            break
        
        action = actions.get(choice)
        if action:
            if choice == '1':
                date, category, amount, note = action()
                add_expense(date, category, amount, note)
            else:
                action()
        else:
            print("\n Invalid choice. Please enter a number from 1 to 7.")
        
        input("\nPress Enter to return to the menu...")

if __name__ == "__main__":
    main()