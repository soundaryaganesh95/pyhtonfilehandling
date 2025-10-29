import os
import sys
import csv
import logging
from typing import List, Dict, Any, Union

# --- Configuration ---
LOG_FILE = "errors.log"
# Set up logging for Task 26
logging.basicConfig(filename=LOG_FILE, level=logging.WARNING,
                    format='%(asctime)s - %(levelname)s - %(message)s')

# --- Custom Exceptions (Tasks 20, 21, 22, 23, 25) ---

class NegativeNumberError(Exception):
    """Custom exception raised when a negative number is encountered (Task 20)."""
    pass

class OddNumberError(Exception):
    """Custom exception raised when an odd number is encountered (Task 21)."""
    pass

class InsufficientFundsError(Exception):
    """Custom exception for ATM withdrawals (Task 22)."""
    pass

class InvalidMarksError(Exception):
    """Custom exception for student marks out of range (Task 23)."""
    pass

class IncorrectUsernameError(Exception):
    """Custom exception for incorrect login username (Task 25)."""
    pass

class PasswordTooShortError(Exception):
    """Custom exception for short login password (Task 25)."""
    pass

# --- Helper Functions ---

def get_float_input(prompt: str) -> Union[float, None]:
    """Helper to safely get a float input."""
    while True:
        try:
            val_str = input(prompt).strip()
            if val_str.lower() == 'q': return None
            return float(val_str)
        except ValueError:
            print("❌ Invalid input. Please enter a valid number.")

def get_int_input(prompt: str) -> Union[int, None]:
    """Helper to safely get an integer input."""
    while True:
        try:
            val_str = input(prompt).strip()
            if val_str.lower() == 'q': return None
            return int(val_str)
        except ValueError:
            print("❌ Invalid input. Please enter a valid integer.")

# --- File Handling Tasks (1-13) ---

def task_01_create_and_write():
    """1. Create a file called data.txt and write 'Hello, File Handling!' into it."""
    file_path = "data.txt"
    try:
        with open(file_path, 'w') as f:
            f.write("Hello, File Handling!")
        print(f"✅ Created and wrote to {file_path}.")
    except Exception as e:
        print(f"🔴 ERROR writing file: {e}")

def task_02_read_and_display():
    """2. Open data.txt and display its content on the console."""
    file_path = "data.txt"
    try:
        with open(file_path, 'r') as f:
            content = f.read()
            print(f"--- Content of {file_path} ---")
            print(content)
            print("-----------------------------")
        print("✅ Content displayed.")
    except FileNotFoundError:
        print(f"❌ File not found. Run Task 1 first to create {file_path}.")
    except Exception as e:
        print(f"🔴 ERROR reading file: {e}")

def task_03_append_data():
    """3. Add 'This is a new line.' to data.txt without overwriting existing content."""
    file_path = "data.txt"
    try:
        with open(file_path, 'a') as f:
            f.write("\nThis is a new line.")
        print(f"✅ Appended data to {file_path}.")
    except FileNotFoundError:
        print(f"❌ File not found. Run Task 1 first to create {file_path}.")
    except Exception as e:
        print(f"🔴 ERROR appending file: {e}")

def task_04_count_words():
    """4. Read a file and count the total number of words in it."""
    file_path = "data.txt"
    try:
        with open(file_path, 'r') as f:
            content = f.read()
            # Simple word count: split content by whitespace
            word_count = len(content.split())
            print(f"✅ Total word count in {file_path}: {word_count}")
    except FileNotFoundError:
        print(f"❌ File not found. Run Task 1 first to create {file_path}.")
    except Exception as e:
        print(f"🔴 ERROR counting words: {e}")

def task_05_copy_contents():
    """5. Copy all content from data.txt into a new file called copy.txt."""
    src_file = "data.txt"
    dest_file = "copy.txt"
    try:
        with open(src_file, 'r') as f_in, open(dest_file, 'w') as f_out:
            f_out.write(f_in.read())
        print(f"✅ Contents copied from {src_file} to {dest_file}.")
    except FileNotFoundError:
        print(f"❌ Source file {src_file} not found. Run Task 1 first.")
    except Exception as e:
        print(f"🔴 ERROR copying file: {e}")

def task_06_read_line_by_line():
    """6. Read a file and display each line separately."""
    file_path = "data.txt"
    try:
        with open(file_path, 'r') as f:
            print(f"--- Lines in {file_path} ---")
            for i, line in enumerate(f, 1):
                print(f"Line {i}: {line.strip()}")
            print("-----------------------------")
        print("✅ Lines displayed.")
    except FileNotFoundError:
        print(f"❌ File not found. Run Task 1 first to create {file_path}.")
    except Exception as e:
        print(f"🔴 ERROR reading lines: {e}")

def task_07_search_word():
    """7. Ask the user for a word and check if it exists in data.txt."""
    file_path = "data.txt"
    try:
        search_word = input("Enter word to search: ").strip()
        if not search_word:
            print("❌ Search word cannot be empty.")
            return

        with open(file_path, 'r') as f:
            content = f.read().lower()
            if search_word.lower() in content:
                print(f"✅ The word '{search_word}' was found in {file_path}.")
            else:
                print(f"❌ The word '{search_word}' was NOT found in {file_path}.")
    except FileNotFoundError:
        print(f"❌ File not found. Run Task 1 first to create {file_path}.")
    except Exception as e:
        print(f"🔴 ERROR searching file: {e}")

def task_08_replace_word():
    """8. Find and replace the word 'old' with 'new' in data.txt."""
    file_path = "data.txt"
    
    # 1. Ensure file content can be replaced (add 'old' if necessary for demo)
    try:
        with open(file_path, 'r') as f:
            current_content = f.read()
    except FileNotFoundError:
        print(f"❌ File not found. Run Task 1 first.")
        return
        
    # Inject 'old' word if it's not present for a guaranteed demo
    if 'old' not in current_content.lower():
        print(f"ℹ️ Adding 'This is an old test.' to {file_path} for replacement demo.")
        with open(file_path, 'a') as f:
            f.write("\nThis is an old test.")
        
    # 2. Read, Replace, Write
    try:
        with open(file_path, 'r') as f:
            content = f.read()
            
        new_content = content.replace("old", "new").replace("Old", "New")
        
        with open(file_path, 'w') as f:
            f.write(new_content)
            
        print(f"✅ Replaced 'old' with 'new' in {file_path}.")
        task_02_read_and_display() # Show result
    except Exception as e:
        print(f"🔴 ERROR replacing word: {e}")

def task_09_store_and_retrieve_list():
    """9. Store a list of names in names.txt and later retrieve them."""
    file_path = "names.txt"
    names_to_store = ["Alice", "Bob", "Charlie", "David"]
    
    # Store list
    try:
        with open(file_path, 'w') as f:
            for name in names_to_store:
                f.write(name + '\n')
        print(f"✅ Stored list of names ({len(names_to_store)}) in {file_path}.")
    except Exception as e:
        print(f"🔴 ERROR storing list: {e}")
        return
        
    # Retrieve list
    retrieved_names = []
    try:
        with open(file_path, 'r') as f:
            retrieved_names = [line.strip() for line in f if line.strip()]
        
        print("\n--- Retrieved Names ---")
        print(retrieved_names)
        print("-----------------------")
        print(f"✅ Retrieved {len(retrieved_names)} names successfully.")
    except Exception as e:
        print(f"🔴 ERROR retrieving list: {e}")

def task_10_count_lines():
    """10. Count and display the total number of lines in data.txt."""
    file_path = "data.txt"
    try:
        with open(file_path, 'r') as f:
            line_count = sum(1 for line in f)
            print(f"✅ Total line count in {file_path}: {line_count}")
    except FileNotFoundError:
        print(f"❌ File not found. Run Task 1 first to create {file_path}.")
    except Exception as e:
        print(f"🔴 ERROR counting lines: {e}")

def task_11_merge_files():
    """11. Merge file1.txt and file2.txt into a new file merged.txt."""
    file1_path = "file1.txt"
    file2_path = "file2.txt"
    merged_path = "merged.txt"
    
    # Ensure source files exist for a successful merge
    try:
        with open(file1_path, 'w') as f: f.write("Content from File 1.\nLine two from File 1.")
        with open(file2_path, 'w') as f: f.write("Content from File 2.\n")
    except Exception as e:
        print(f"🔴 ERROR creating source files: {e}")
        return

    try:
        with open(merged_path, 'w') as f_out:
            # Read and write content from file1
            with open(file1_path, 'r') as f1:
                f_out.write(f1.read())
                f_out.write("\n--- End of File 1 ---\n")
                
            # Read and write content from file2
            with open(file2_path, 'r') as f2:
                f_out.write(f2.read())
                
        print(f"✅ Merged {file1_path} and {file2_path} into {merged_path}.")
        # Optional: display merged content
        with open(merged_path, 'r') as f:
            print(f"--- Content of {merged_path} ---")
            print(f.read().strip())
            print("-----------------------------")
            
    except Exception as e:
        print(f"🔴 ERROR merging files: {e}")

def task_12_work_with_csv():
    """12. Create a CSV file and store student names with their scores, then read and display."""
    file_path = "students.csv"
    students_data = [
        {'Name': 'Sarah', 'Score': 95},
        {'Name': 'Leo', 'Score': 88},
        {'Name': 'Mia', 'Score': 75}
    ]
    header = ['Name', 'Score']
    
    # 1. Create and Write CSV
    try:
        with open(file_path, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=header)
            writer.writeheader()
            writer.writerows(students_data)
        print(f"✅ Created and wrote data to {file_path}.")
    except Exception as e:
        print(f"🔴 ERROR writing CSV: {e}")
        return
        
    # 2. Read and Display CSV
    retrieved_data = []
    try:
        with open(file_path, 'r', newline='') as f:
            reader = csv.DictReader(f)
            retrieved_data = list(reader)
        
        print("\n--- Retrieved Student Records ---")
        for record in retrieved_data:
            print(f"Name: {record['Name']}, Score: {record['Score']}")
        print("-----------------------------------")
        print(f"✅ Read {len(retrieved_data)} records from CSV.")
    except Exception as e:
        print(f"🔴 ERROR reading CSV: {e}")

def task_13_remove_blank_lines():
    """13. Remove empty lines from data.txt and save the cleaned content to a new file cleaned.txt."""
    src_file = "data.txt"
    dest_file = "cleaned.txt"
    
    # Ensure source file has blank lines for a meaningful demo
    try:
        with open(src_file, 'w') as f:
            f.write("Line 1\n\n\nLine 2\n")
            f.write("\nThis line is new.\n")
    except Exception as e:
        print(f"🔴 ERROR preparing {src_file}: {e}")
        return

    try:
        cleaned_lines = []
        with open(src_file, 'r') as f:
            for line in f:
                # Keep lines that are not just whitespace
                if line.strip():
                    cleaned_lines.append(line) 
        
        with open(dest_file, 'w') as f_out:
            f_out.writelines(cleaned_lines)
            
        print(f"✅ Blank lines removed from {src_file} and saved to {dest_file}.")
        print(f"--- Content of {dest_file} (cleaned) ---")
        with open(dest_file, 'r') as f:
            print(f.read().strip())
        print("-----------------------------------------")
        
    except FileNotFoundError:
        print(f"❌ Source file {src_file} not found. Run Task 1 first.")
    except Exception as e:
        print(f"🔴 ERROR removing blank lines: {e}")

# --- Exception Handling Tasks (14-25) ---

def task_14_simple_division():
    """14. Write a program that asks the user for two numbers and divides them. Handle ZeroDivisionError."""
    print("\n--- Simple Division ---")
    
    numerator = get_float_input("Enter the numerator: ")
    if numerator is None: return

    denominator = get_float_input("Enter the denominator: ")
    if denominator is None: return

    try:
        result = numerator / denominator
        print(f"✅ Result: {numerator} / {denominator} = {result}")
    except ZeroDivisionError:
        print("🔴 ERROR: Cannot divide by zero.")
    except Exception as e:
        print(f"🔴 An unexpected error occurred: {e}")

def task_15_handle_value_error():
    """15. Ask the user for their age and ensure they enter a valid number. Handle ValueError."""
    print("\n--- Age Validator ---")
    while True:
        try:
            age_input = input("Enter your age: ").strip()
            if age_input.lower() == 'q': return
            
            age = int(age_input)
            if age < 0:
                print("❌ Age cannot be negative.")
                continue
            print(f"✅ Age successfully validated: {age} years.")
            break
        except ValueError:
            print("🔴 ERROR: Invalid input. Please enter a whole number for age.")

def task_16_list_index_error_handling():
    """16. Create a list with 5 elements and ask the user for an index to access. Handle IndexError."""
    my_list = ['apple', 'banana', 'cherry', 'date', 'elderberry']
    print(f"\n--- List Index Checker (List size: {len(my_list)}) ---")
    print(f"List: {my_list}")
    
    index_to_access = get_int_input(f"Enter an index (0 to {len(my_list)-1}): ")
    if index_to_access is None: return
    
    try:
        item = my_list[index_to_access]
        print(f"✅ Item at index {index_to_access}: {item}")
    except IndexError:
        print(f"🔴 ERROR: Invalid index {index_to_access}. The list only has indices from 0 to {len(my_list) - 1}.")
    except Exception as e:
        print(f"🔴 An unexpected error occurred: {e}")

def task_17_key_error_handling():
    """17. Handle KeyError in Dictionary."""
    student_marks = {'Alex': 85, 'Ben': 92, 'Chloe': 78}
    print("\n--- Dictionary Key Finder ---")
    print(f"Available students: {', '.join(student_marks.keys())}")
    
    student_name = input("Enter student name to check marks: ").strip()
    if not student_name: return
    
    try:
        marks = student_marks[student_name]
        print(f"✅ {student_name}'s marks: {marks}")
    except KeyError:
        print(f"🔴 ERROR: Student '{student_name}' not found in the records.")
    except Exception as e:
        print(f"🔴 An unexpected error occurred: {e}")

def task_18_file_not_found_handling():
    """18. Ask the user for a filename to read. Handle FileNotFoundError."""
    print("\n--- File Existence Checker ---")
    filename = input("Enter filename to read (e.g., data.txt, non_existent.txt): ").strip()
    if not filename: return
    
    try:
        with open(filename, 'r') as f:
            print(f"✅ File '{filename}' opened successfully. First line: {f.readline().strip()}")
    except FileNotFoundError:
        print(f"🔴 ERROR: The file '{filename}' does not exist.")
    except Exception as e:
        print(f"🔴 ERROR accessing file: {e}")

def task_19_multiple_exception_handling():
    """19. Handle both ZeroDivisionError and ValueError in a single try block."""
    print("\n--- Multiple Exception Handler ---")
    
    number_input = input("Enter a number to divide 100 by: ").strip()
    if not number_input: return
    
    try:
        divisor = float(number_input)
        result = 100 / divisor
        print(f"✅ Result: 100 / {divisor} = {result}")
    except (ZeroDivisionError, ValueError):
        print("🔴 ERROR: Invalid input! You must enter a non-zero number.")
    except Exception as e:
        print(f"🔴 An unexpected error occurred: {e}")

def task_20_custom_exception_negative():
    """20. Write a function that raises a custom exception if a number is negative."""
    def check_positive(num):
        if num < 0:
            raise NegativeNumberError("Number cannot be negative.")
        return num

    print("\n--- Custom Negative Number Checker ---")
    number = get_float_input("Enter a number: ")
    if number is None: return

    try:
        result = check_positive(number)
        print(f"✅ Number is valid: {result}")
    except NegativeNumberError as e:
        print(f"🔴 CUSTOM ERROR: {e}")
    except Exception as e:
        print(f"🔴 An unexpected error occurred: {e}")

def task_21_custom_exception_odd():
    """21. Raise a custom exception if the number is odd."""
    def check_even(num: int):
        if num % 2 != 0:
            raise OddNumberError(f"Number {num} is odd. Only even numbers allowed.")
        return num

    print("\n--- Custom Even Number Checker ---")
    number = get_int_input("Enter a whole number: ")
    if number is None: return

    try:
        result = check_even(number)
        print(f"✅ Number is even and valid: {result}")
    except OddNumberError as e:
        print(f"🔴 CUSTOM ERROR: {e}")
    except Exception as e:
        print(f"🔴 An unexpected error occurred: {e}")

def task_22_atm_withdrawal_system():
    """22. ATM Withdrawal System with ValueError and Custom Exception for insufficient balance."""
    class ATM:
        def __init__(self, balance=1000.00):
            self.balance = balance
        
        def withdraw(self, amount):
            amount = float(amount)
            if amount <= 0:
                raise ValueError("Withdrawal amount must be positive.")
            if amount > self.balance:
                raise InsufficientFundsError(f"Insufficient funds. Available: ${self.balance:,.2f}")
            
            self.balance -= amount
            print(f"✅ Withdrawal successful. New balance: ${self.balance:,.2f}")

    print("\n--- ATM Withdrawal Demo (Starting Balance: $1000.00) ---")
    atm = ATM()
    amount_input = input("Enter amount to withdraw: ").strip()
    if not amount_input: return

    try:
        atm.withdraw(amount_input)
    except ValueError:
        print("🔴 ERROR: Invalid input. Please enter a valid, positive number.")
    except InsufficientFundsError as e:
        print(f"🔴 CUSTOM ERROR: {e}")
    except Exception as e:
        print(f"🔴 An unexpected error occurred: {e}")

def task_23_student_marks_validation():
    """23. Ask the user for student marks (0-100). Raise a custom exception if marks are out of range."""
    def validate_marks(marks):
        if marks < 0 or marks > 100:
            raise InvalidMarksError(f"Marks must be between 0 and 100. Entered: {marks}")
        return marks

    print("\n--- Student Marks Validator ---")
    marks = get_float_input("Enter student marks (0-100): ")
    if marks is None: return

    try:
        valid_marks = validate_marks(marks)
        print(f"✅ Marks are valid: {valid_marks}")
    except InvalidMarksError as e:
        print(f"🔴 CUSTOM ERROR: {e}")
    except Exception as e:
        print(f"🔴 An unexpected error occurred: {e}")

def task_24_divide_and_save_result():
    """24. Divide and Save Result in File. Handle ZeroDivisionError, ValueError, and FileNotFoundError."""
    file_path = "result.txt"
    print("\n--- Divide and Save ---")
    
    numerator = input("Enter numerator: ").strip()
    denominator = input("Enter denominator: ").strip()
    
    try:
        num = float(numerator)
        den = float(denominator)
        
        result = num / den
        
        # Save result (potential FileNotFoundError if path is invalid, but handled generally here)
        with open(file_path, 'w') as f:
            f.write(f"Result of {num} / {den} = {result}")
        print(f"✅ Division successful and result saved to {file_path}.")
        
    except ValueError:
        print("🔴 ERROR: Invalid input. Please enter valid numbers.")
    except ZeroDivisionError:
        print("🔴 ERROR: Cannot divide by zero.")
    except FileNotFoundError:
        print(f"🔴 ERROR: Could not find/create the file {file_path}.")
    except Exception as e:
        print(f"🔴 An unexpected error occurred: {e}")

def task_25_login_authentication():
    """25. Login Authentication with Custom Exception for incorrect username or short password."""
    print("\n--- Login Authentication Demo ---")
    
    username = input("Enter username (expected 'admin'): ").strip()
    password = input("Enter password (min 6 chars): ").strip()

    try:
        if username != "admin":
            raise IncorrectUsernameError(f"Username '{username}' is incorrect.")
        
        if len(password) < 6:
            raise PasswordTooShortError("Password must be at least 6 characters long.")
            
        print("✅ Login successful! Welcome, admin.")
        
    except IncorrectUsernameError as e:
        print(f"🔴 CUSTOM ERROR: {e}")
    except PasswordTooShortError as e:
        print(f"🔴 CUSTOM ERROR: {e}")
    except Exception as e:
        print(f"🔴 An unexpected error occurred: {e}")

def task_26_exception_logging():
    """26. Modify any program to log errors into errors.log instead of printing them. (Demonstrated here using FileNotFoundError)."""
    print("\n--- Exception Logging Demo (Check errors.log file) ---")
    filename = "non_existent_file_for_log.txt"
    
    try:
        with open(filename, 'r') as f:
            print("Successfully read the file (should not happen in this demo).")
    except FileNotFoundError:
        error_msg = f"File not found during Task 26 execution: '{filename}'"
        # Log the error instead of just printing it
        logging.warning(error_msg)
        print(f"✅ A FileNotFoundError occurred and was logged to {LOG_FILE}.")
        print("   (Check the contents of the file named 'errors.log' to see the entry.)")
    except Exception as e:
        logging.error(f"Unexpected error during Task 26: {e}")
        print("🔴 An unexpected error was logged.")


# --- Main CLI Application ---

def display_menu():
    """Displays the main menu options."""
    print("\n" + "="*50)
    print("        PYTHON 26-IN-1 PROGRAMMING CHALLENGE")
    print("="*50)
    print("--- File Handling (1-13) ---")
    print(" 1. Create and Write to a File (data.txt)")
    print(" 2. Read a File and Display Content (data.txt)")
    print(" 3. Append Data to an Existing File (data.txt)")
    print(" 4. Count the Number of Words in a File (data.txt)")
    print(" 5. Copy Contents from One File to Another (copy.txt)")
    print(" 6. Read a File Line by Line (data.txt)")
    print(" 7. Search for a Word in a File (data.txt)")
    print(" 8. Replace a Word in a File ('old' with 'new')")
    print(" 9. Store and Retrieve a List in a File (names.txt)")
    print("10. Count the Number of Lines in a File (data.txt)")
    print("11. Merge Two Files into One (merged.txt)")
    print("12. Work with CSV Files (create/read students.csv)")
    print("13. Remove Blank Lines from a File (cleaned.txt)")
    print("--- Exception Handling & Logic (14-26) ---")
    print("14. Simple Division Program (ZeroDivisionError)")
    print("15. Handling Invalid Input (ValueError)")
    print("16. List Index Error Handling (IndexError)")
    print("17. KeyError Handling in Dictionary (KeyError)")
    print("18. File Handling with Exception (FileNotFoundError)")
    print("19. Multiple Exception Handling (ZeroDivision/ValueError)")
    print("20. Custom Exception for Negative Numbers")
    print("21. Custom Exception for Odd Numbers")
    print("22. ATM Withdrawal System (Custom InsufficientFundsError)")
    print("23. Student Marks Validation System (Custom InvalidMarksError)")
    print("24. Divide and Save Result (Multiple File/Math Exceptions)")
    print("25. Login Authentication (Custom Login Exceptions)")
    print("26. Exception Logging System (Log to errors.log)")
    print(" Q. Save & Exit")
    print("="*50)

def main():
    """Runs the main command-line interface."""
    
    task_map = {
        '1': task_01_create_and_write, '2': task_02_read_and_display, 
        '3': task_03_append_data, '4': task_04_count_words, 
        '5': task_05_copy_contents, '6': task_06_read_line_by_line, 
        '7': task_07_search_word, '8': task_08_replace_word, 
        '9': task_09_store_and_retrieve_list, '10': task_10_count_lines, 
        '11': task_11_merge_files, '12': task_12_work_with_csv, 
        '13': task_13_remove_blank_lines, '14': task_14_simple_division, 
        '15': task_15_handle_value_error, '16': task_16_list_index_error_handling, 
        '17': task_17_key_error_handling, '18': task_18_file_not_found_handling, 
        '19': task_19_multiple_exception_handling, '20': task_20_custom_exception_negative, 
        '21': task_21_custom_exception_odd, '22': task_22_atm_withdrawal_system, 
        '23': task_23_student_marks_validation, '24': task_24_divide_and_save_result, 
        '25': task_25_login_authentication, '26': task_26_exception_logging
    }
    
    while True:
        display_menu()
        choice = input("Enter task number (1-26) or 'Q' to quit: ").strip().lower()

        if choice == 'q':
            print("\nShutting down the challenge program. Goodbye! 👋")
            sys.exit(0)
        
        if choice in task_map:
            print(f"\n<<< RUNNING TASK {choice} >>>")
            task_map[choice]()
            print(f"\n<<< END OF TASK {choice} >>>")
            input("\nPress Enter to return to the main menu...")
        else:
            print("❌ Invalid choice. Please enter a number from 1 to 26, or 'Q'.")

if __name__ == "__main__":
    main()
