import json
import os
from datetime import datetime

def load_expenses(filename):
    # if os.path.exists(filename):
    #     with open(filename, 'r') as file:
    #         return json.load(file)
    # return []
    try:
        with open(filename, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"Error: '{filename}' file not found.")
        ans = input("Do you want to start with an empty file? (Yes or No): ").lower()
        if ans == "yes":
            return []
        else:
            exit()
    except json.JSONDecodeError:
        print("Error: Failed to decode JSON. Check the file format.")

def save_exp_to_file(expenses, filename):
    try:
        with open(filename, 'w') as file:
            json.dump(expenses, file, indent=4)
        print("Expenses saved successfully. Goodbye!")
    except Exception as e:
        print(f"Error writing to {filename}:", e)

def add_expenses(expenses):
    description = input("Enter Expense description: ").strip()
    try:
        
        amount = float(input("Enter Expense amount: "))
    except ValueError:
        print("Invalide amount. Please enter a number.")
    category = input("Enter category: ").strip()
    date = input("Enter date in this fomart (DD/MM/YYYY) or press Enter for current date: ").strip()
    
    if not date:
        date = datetime.now().strftime("%d/%m/%Y")

    expen = {"description": description, "amount": amount, "category": category, "date": date}
    expenses.append(expen)
    print(f"{description} expense added successfully.")

def view_expenses(expenses):
    
    if not expenses:
        print("\nNo expenses available.")
        return
    print("\nExpenses List:")
    for i, expens in enumerate(expenses, start=1):
        print(f"{i}. {expens["description"]} | Ksh{expens["amount"]} | {expens["category"]} | {expens["date"]}")
        print("-" * 53)

def search_expense_by_category(expenses):
    if not expenses:
        print("No espenses available to search.")
        return
    search = input("Enter category you want to search: ")
    results = [expen for expen in expenses if expen['category'].lower() == search.lower()]
    
    if results:
        print(f"\nExpenses in category '{search}':")
        for i, expen in enumerate(results, start=1):
            print(f"{i}. {expen["description"]} {expen["amount"]} | {expen["category"]} | {expen["date"]}")
    else:
        print(f"No expense found in category '{search}'.")

def summarize_expenses_by_category(expenses):
    """Summarize total expenses by category."""
    if not expenses:
        print("No expenses to summarize.")
        return
    summary = {}
    overall_total = 0
    
    for expen in expenses:
        category = expen['category']
        amount = expen['amount']
        summary[category] = summary.get(category, 0) + amount
        overall_total += amount

    print("\nExpense Summary by Category:")
    for category, total in summary.items():
        print(f"{category}: Ksh{total}")
    print(f"\nTotal Expence: Ksh{overall_total}")
def delete_expense(expenses):
    if not expenses:
        print("\nNo expence to delete.")
        return
    view_expenses(expenses)
    try:
        index = int(input("\nEnter expense number to delete: ")) - 1
        if 0 <= index < len(expenses):
            removed_expense = expenses.pop(index)
            print(f"\nExpense '{removed_expense['description']}' deleted.")
        else:
            print("Invalid expense number.")
    except ValueError:
        print("Please enter a valid number.")
        
def clear_expenses(expenses):
    """Clear all expenses."""
    confirm = input("Are you sure you want to clear all expenses? (Yes or No): ").lower()
    if confirm == "yes":
        expenses.clear()
        print("All expenses cleared.")
    else:
        print("Operation canceled.")
        
def sort_expenses_by_date(expenses):
    """Sort expenses by date."""
    if not expenses:
        print("No expenses available to sort.")
        return
    try:
        expenses.sort(key=lambda expen: datetime.strptime(expen['date'], "%d/%m/%Y"))
        print("Expenses sorted by date.")
        view_expenses(expenses)
    except KeyError:
        print("Error: One or more expenses are missing the 'date' field.")
    except Exception as e:
        print(f"An error occurred while sorting: {e}")


def display_menu():
    print("\nExpenses Menu:")
    print("1. View Expenses.")
    print("2. Add an Expense.")
    print("3. Delete an Expense.")
    print("4. Clear all Expenses.")
    print("5. Search Expense by Category.")
    print("6. Summarize Expenses by Category.")
    print("7. Sort Expenses by date.")
    print("8. Save and Exit.")
    
def main():
    filename = "expenses.json"
    expenses = load_expenses(filename)
    
    while True:
        display_menu()
        choice = input("Enter your choice: ")
        if choice == "1":
            view_expenses(expenses)
        elif choice == "2":
            add_expenses(expenses)
        elif choice == "3":
            delete_expense(expenses)
        elif choice == "4":
            clear_expenses(expenses)
        elif choice == "5":
            search_expense_by_category(expenses)
        elif choice == "6":
            summarize_expenses_by_category(expenses)
        elif choice == "7":
            sort_expenses_by_date(expenses)
        elif choice == "8":
            save_exp_to_file(expenses, filename)
            break
        else:
            print("Invalid choice. Please select a valid option.")
            
if __name__ == "__main__":
    main()