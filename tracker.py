import pandas as pd
import os
from datetime import date

FILE_NAME = "expenses.csv"

def initialize_file():
    # If the file doesn't exist, create it with headers
    if not os.path.exists(FILE_NAME):
        df = pd.DataFrame(columns=["Date", "Description", "Category", "Amount"])
        df.to_csv(FILE_NAME, index=False)

def add_expense():
    # Get user input
    date_today = date.today()
    desc = input("Enter description (e.g., Coffee): ")
    cat = input("Enter category (e.g., Food): ")
    
    # Simple error handling for numbers
    while True:
        try:
            amount = float(input("Enter amount: "))
            break
        except ValueError:
            print("Please enter a valid number.")

    # Create a new dictionary for the row
    new_data = {
        "Date": [date_today],
        "Description": [desc],
        "Category": [cat],
        "Amount": [amount]
    }
    
    # Convert to DataFrame and append to CSV
    new_df = pd.DataFrame(new_data)
    new_df.to_csv(FILE_NAME, mode='a', header=False, index=False)
    print("Expense added successfully!")

def view_summary():
    if os.path.exists(FILE_NAME):
        # Read the CSV into a Pandas DataFrame
        df = pd.read_csv(FILE_NAME)
        print("\n--- Expense Summary ---")
        print(df)
        
        # Calculate total
        total = df['Amount'].sum()
        print(f"\nTotal Spent: ${total:.2f}")
    else:
        print("No expenses recorded yet.")

if __name__ == "__main__":
    initialize_file()
    while True:
        print("\n1. Add Expense")
        print("2. View Summary")
        print("3. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_summary()
        elif choice == '3':
            break