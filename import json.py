import json
import os
from datetime import datetime

# File to store expense data
DATA_FILE = "expenses.json"

def load_data():
    """Loads expenses from the JSON file if it exists."""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as file:
                return json.load(file)
        except (json.JSONDecodeError, IOError):
            return []
    return []

def save_data(expenses):
    """Saves the list of expenses to the JSON file."""
    try:
        with open(DATA_FILE, 'w') as file:
            json.dump(expenses, file, indent=4)
        print("Data saved successfully.")
    except IOError:
        print("Error saving data.")

def add_expense(expenses):
    """Adds a new expense with amount, category, and date."""
    try:
        amount = float(input("Enter amount: "))
        category = input("Enter category (e.g., Food, Transport): ").strip()
        date_entry = input("Enter date (YYYY-MM-DD) or leave blank for today: ").strip()
        
        if not date_entry:
            date_entry = datetime.now().strftime("%Y-%m-%d")
        
        # Validating date format
        try:
            datetime.strptime(date_entry, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Using today's date.")
            date_entry = datetime.now().strftime("%Y-%m-%d")

        expense = {
            "amount": amount,
            "category": category,
            "date": date_entry
        }
        expenses.append(expense)
        save_data(expenses)
        print("Expense added successfully!")
    except ValueError:
        print("Invalid input for amount. Please enter a number.")

def view_summary(expenses):
    """Displays total spending by category and overall."""
    if not expenses:
        print("No expenses recorded yet.")
        return

    total_spending = 0
    category_totals = {}

    print("\n--- Expense Summary ---")
    for expense in expenses:
        amt = expense['amount']
        cat = expense['category']
        
        total_spending += amt
        if cat in category_totals:
            category_totals[cat] += amt
        else:
            category_totals[cat] = amt

    print(f"Overall Total Spending: ${total_spending:.2f}")
    print("\nSpending by Category:")
    for cat, total in category_totals.items():
        print(f"  - {cat}: ${total:.2f}")

def main():
    expenses = load_data()
    
    while True:
        print("\n=== Personal Expense Tracker ===")
        print("1. Add Expense")
        print("2. View Summary")
        print("3. Exit")
        
        choice = input("Enter choice (1-3): ")
        
        if choice == '1':
            add_expense(expenses)
        elif choice == '2':
            view_summary(expenses)
        elif choice == '3':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()