import sys
import datetime
from typing import List, Dict, Any, Union

# Define the file path for storing expenses
EXPENSE_FILE = "expenses.txt"
# Define the format for storing data: Category|Amount|Date
RECORD_DELIMITER = "|"

# --- 1. Expense Tracker System Class ---

class ExpenseTracker:
    """Manages adding, viewing, and calculating total expenses, storing data in a file."""
    
    def __init__(self):
        self.file_path = EXPENSE_FILE

    def _get_validated_float_input(self, prompt: str) -> float:
        """Helper to safely get a float input for amount, raising ValueError on failure."""
        input_str = input(prompt).strip()
        try:
            amount = float(input_str)
            if amount <= 0:
                raise ValueError("Amount must be a positive number.")
            return amount
        except ValueError:
            raise ValueError("Invalid amount. Please enter a valid positive number.")
            
    def _validate_date(self, date_str: str) -> str:
        """Helper to validate date format (YYYY-MM-DD)."""
        try:
            # Attempt to parse the date string
            datetime.datetime.strptime(date_str, '%Y-%m-%d')
            return date_str
        except ValueError:
            raise ValueError("Invalid date format. Please use YYYY-MM-DD (e.g., 2024-05-20).")

    def add_expense(self):
        """
        Gathers expense details from the user and appends the record to the file.
        """
        print("\n--- Add New Expense ---")
        category = input("Enter category (e.g., Food, Rent, Travel): ").strip()
        if not category:
            print("❌ Category cannot be empty.")
            return

        try:
            # Input and validate Amount (ValueError handling)
            amount = self._get_validated_float_input("Enter amount: $")
            
            # Input and validate Date (ValueError handling)
            date_str = self._validate_date(input("Enter date (YYYY-MM-DD): ").strip())
            
        except ValueError as e:
            print(f"🔴 INPUT ERROR: {e}")
            return
        
        # Format the record
        record = f"{category}{RECORD_DELIMITER}{amount:.2f}{RECORD_DELIMITER}{date_str}\n"

        # Write to file (appending mode 'a')
        try:
            with open(self.file_path, 'a') as f:
                f.write(record)
            print(f"✅ Expense added: {category} | ${amount:.2f} | {date_str}")
        except IOError as e:
            print(f"🔴 FILE ERROR: Could not write to {self.file_path}. {e}")


    def view_expenses(self):
        """
        Reads all expenses from the file and displays them neatly.
        """
        print("\n--- All Recorded Expenses ---")
        try:
            with open(self.file_path, 'r') as f:
                lines = f.readlines()
                if not lines:
                    print("No expenses recorded yet.")
                    return
                
                # Print header
                print(f"{'Category':<15} | {'Amount':<10} | {'Date':<10}")
                print("-" * 37)
                
                for line in lines:
                    line = line.strip()
                    if not line:
                        continue
                        
                    parts = line.split(RECORD_DELIMITER)
                    if len(parts) == 3:
                        category, amount, date = parts
                        print(f"{category:<15} | ${amount:<9} | {date:<10}")
                    else:
                        print(f"⚠️ Corrupted record ignored: {line}")
                        
        except FileNotFoundError:
            print(f"❌ File not found. No expenses have been saved yet to {self.file_path}.")
        except Exception as e:
            print(f"🔴 ERROR reading file: {e}")

    def get_total_expenditure(self):
        """
        Calculates and displays the total expenditure recorded in the file.
        """
        total = 0.0
        
        print("\n--- Total Expenditure Calculation ---")
        try:
            with open(self.file_path, 'r') as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                        
                    parts = line.split(RECORD_DELIMITER)
                    if len(parts) == 3:
                        try:
                            # Attempt to parse the amount (ValueError handling for corrupted amount data)
                            amount = float(parts[1])
                            total += amount
                        except ValueError:
                            print(f"⚠️ Skipping corrupted amount in record: {line}")
                        
        except FileNotFoundError:
            print(f"❌ File not found. No expenses have been saved yet to {self.file_path}.")
            return

        print(f"\nTOTAL EXPENDITURE: ${total:,.2f}")
        print("-" * 30)

# --- 2. Main Application CLI ---

def main():
    """Runs the main command-line interface for the Expense Tracker."""
    tracker = ExpenseTracker()
    
    while True:
        print("\n" + "="*50)
        print("         💰 SIMPLE EXPENSE TRACKER 📅")
        print("="*50)
        print("1. Add New Expense")
        print("2. View All Expenses")
        print("3. Calculate Total Expenditure")
        print("Q. Exit")
        print("-" * 50)
        
        choice = input("Enter your choice: ").strip().lower()

        if choice == 'q':
            print(f"Data saved in {tracker.file_path}. Goodbye!")
            sys.exit(0)
        
        elif choice == '1':
            tracker.add_expense()
            
        elif choice == '2':
            tracker.view_expenses()
            
        elif choice == '3':
            tracker.get_total_expenditure()
            
        else:
            print("❌ Invalid choice. Please select an option from 1-3 or 'Q'.")

if __name__ == "__main__":
    # Ensure a basic empty file exists if it's the very first run, preventing file not found 
    # for task 2 and 3 if the user runs them first, although the methods handle it.
    try:
        with open(EXPENSE_FILE, 'a'): pass
    except:
        pass 
        
    main()
