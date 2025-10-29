import sys

# --- 1. Custom Exception ---
class InvalidMarksError(Exception):
    """Custom exception raised when marks are outside the valid range (0-100)."""
    def __init__(self, message, marks):
        self.message = message
        self.marks = marks
        super().__init__(self.message)

# --- 2. Grade Calculation Function ---
def calculate_grade(marks):
    """
    Calculates the letter grade (A, B, C, D, F) based on the given marks.
    Assumes marks have already been validated to be between 0 and 100.
    
    Grading Scale:
    A: 90-100
    B: 80-89
    C: 70-79
    D: 60-69
    F: < 60
    """
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"

# --- 3. Main CLI Functionality ---

def get_student_marks():
    """
    Prompts user for marks and handles all required exceptions:
    - ValueError for non-numeric input.
    - InvalidMarksError (Custom Exception) for marks outside 0-100 range.
    """
    while True:
        try:
            # 1. Get input
            mark_input = input("Enter student's marks (0-100, or 'q' to quit): ").strip()
            
            if mark_input.lower() == 'q':
                return None
            
            # 2. Handle non-numeric input (ValueError is raised if conversion fails)
            marks = float(mark_input)
            
            # 3. Handle out-of-range marks (Custom Exception)
            if marks < 0 or marks > 100:
                raise InvalidMarksError(
                    f"Marks must be between 0 and 100. Entered: {marks}.",
                    marks
                )
            
            return marks

        except ValueError:
            # Catches error when float() conversion fails (non-numeric input)
            print("❌ Invalid Input: Please enter a numeric value for marks.")
        except InvalidMarksError as e:
            # Catches the custom exception for range errors
            print(f"🔴 ERROR: {e.message}")
        except Exception as e:
            # Catch any unexpected system errors
            print(f"An unexpected error occurred: {e}")

def main():
    """Runs the main command-line interface for the Grade Calculator."""
    
    print("\n--- 🎓 Student Grade Calculator ---")
    
    while True:
        # Get marks, handling all input errors internally
        marks = get_student_marks()
        
        if marks is None:
            print("\nExiting Grade Calculator. Goodbye! 👋")
            sys.exit(0)
        
        # Calculate and display grade only if valid marks were returned
        grade = calculate_grade(marks)
        
        print("\n===============================")
        print(f"  Marks Entered: {marks:.2f}")
        print(f"  Calculated Grade: {grade}")
        print("===============================")

if __name__ == "__main__":
    main()
