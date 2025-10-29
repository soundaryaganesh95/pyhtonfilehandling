import os
import sys
import csv

# --- Configuration ---
DATA_FILE = "students.csv"
HEADER = ['Name', 'Age', 'Grade']
STUDENTS = [] # Global list to hold the student records in memory

# --- 1. File Handling Functions (CSV) ---

def load_students():
    """Loads student records from the CSV file into the global STUDENTS list."""
    global STUDENTS
    STUDENTS = [] # Ensure list is empty before loading
    
    # Check if file exists and is not empty before attempting to read
    if os.path.exists(DATA_FILE) and os.path.getsize(DATA_FILE) > 0:
        try:
            # Use 'newline=' to prevent extra blank rows on some OS
            with open(DATA_FILE, 'r', newline='') as f:
                reader = csv.DictReader(f)
                STUDENTS = list(reader)
            print(f"✅ Loaded {len(STUDENTS)} student records from {DATA_FILE}.")
        except IOError as e:
            print(f"🔴 ERROR: Could not read {DATA_FILE}. Starting with empty list. ({e})")
        except Exception as e:
            print(f"🔴 ERROR: Failed to parse CSV file. Starting with empty list. ({e})")
    else:
        print(f"⚠️ {DATA_FILE} not found or is empty. Starting with an empty student list.")

def save_students():
    """Writes the current student records from the global STUDENTS list back to the CSV file."""
    global STUDENTS
    try:
        with open(DATA_FILE, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=HEADER)
            writer.writeheader()
            writer.writerows(STUDENTS)
        print(f"✅ Saved {len(STUDENTS)} student records to {DATA_FILE}.")
    except IOError as e:
        print(f"🔴 ERROR: Could not write to {DATA_FILE}. Changes not saved. ({e})")

# --- 2. Input Validation Helpers ---

def get_valid_input(prompt, data_type=str):
    """General helper for validated user input."""
    while True:
        value = input(prompt).strip()
        if not value:
            print("❌ Input cannot be empty.")
            continue
        try:
            if data_type == int:
                val = int(value)
                if val <= 0:
                    print("❌ Age must be a positive number.")
                    continue
                return str(val) # Return as string for uniform data storage in CSV
            return value
        except ValueError:
            print(f"❌ Invalid input. Expected a number for {prompt.split(':')[0]}.")


# --- 3. Student Management Functions ---

def _format_table(records, title):
    """Helper to display records (all or search results) in a formatted table."""
    if not records:
        print(f"\n⚠️ No {title.lower()} to display.")
        return

    print(f"\n--- 🧑‍🎓 {title} ---")
    
    # Calculate column widths based on header and data length
    col_widths = {key: len(key) for key in HEADER}
    for student in records:
        for key in HEADER:
            col_widths[key] = max(col_widths[key], len(student.get(key, '')))
            
    # Define row formatting function
    def format_row(data, width_map):
        return "| " + " | ".join(f"{data.get(key, ''):<{width_map[key]}}" for key in HEADER) + " |"
        
    # Create the separator line
    separator = "+" + "+".join("-" * (w + 2) for w in col_widths.values()) + "+"
    
    # Print the table
    print(separator)
    print(format_row({key: key for key in HEADER}, col_widths)) # Header row
    print(separator)
    for student in records:
        print(format_row(student, col_widths))
    print(separator)


def add_student():
    """Prompts the user for student details and adds a record."""
    print("\n--- ➕ Add New Student ---")
    
    name = get_valid_input("Enter Name: ")
    if name is None: return

    age = get_valid_input("Enter Age: ", data_type=int)
    if age is None: return

    grade = get_valid_input("Enter Grade (e.g., A, 92%): ")
    if grade is None: return

    new_student = {
        'Name': name,
        'Age': age,
        'Grade': grade
    }
    
    global STUDENTS
    STUDENTS.append(new_student)
    print(f"✅ Student {name} added successfully.")

def view_students():
    """Displays all student records in a formatted table."""
    global STUDENTS
    _format_table(STUDENTS, "All Student Records")

def search_student():
    """Searches for a student by name and displays matching records."""
    global STUDENTS
    if not STUDENTS:
        print("\n⚠️ Cannot search. No student records found.")
        return

    search_term = input("Enter the name (or part of the name) to search: ").strip().lower()
    if not search_term:
        print("❌ Search term cannot be empty.")
        return

    matching_students = [
        student for student in STUDENTS 
        if search_term in student.get('Name', '').lower()
    ]
    
    _format_table(matching_students, f"Search Results for '{search_term}' ({len(matching_students)} found)")


# --- 4. Main CLI Application ---

def main():
    """Runs the main command-line interface for the Student Records Manager."""
    
    # Load students at startup
    load_students()
    
    print("\n--- 📚 Student Records Management System ---")
    
    while True:
        print("\n*** Main Menu ***")
        print("1. Add Student Details (Name, Age, Grade)")
        print("2. View All Students")
        print("3. Search for a Student (by Name)")
        print("4. Save & Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            save_students()
            print("\nShutting down. Goodbye! 👋")
            sys.exit(0)
        else:
            print("❌ Invalid choice. Please enter a number from 1 to 4.")

if __name__ == "__main__":
    main()
