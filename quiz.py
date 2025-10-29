import sys
import csv
import os # Added for checking file existence and size
from typing import List, Dict, Any, Union

# Define the file path and CSV header
SCORE_FILE = "scores.csv"
HEADER = ["Name", "Subject", "Score"]

# --- 1. Quiz Score Manager System Class ---

class QuizScoreManager:
    """Manages adding, viewing, and searching student quiz scores, storing data in a CSV file."""
    
    def __init__(self):
        self.file_path = SCORE_FILE
        self.header = HEADER

    def _get_validated_int_input(self, prompt: str) -> int:
        """Helper to safely get an integer score (0-100), raising ValueError on failure."""
        input_str = input(prompt).strip()
        try:
            score = int(input_str)
            if not 0 <= score <= 100:
                raise ValueError("Score must be between 0 and 100.")
            return score
        except ValueError:
            raise ValueError("Invalid score. Please enter a whole number between 0 and 100.")

    def add_score(self):
        """
        Gathers score details from the user and appends the record to the CSV file.
        """
        print("\n--- Enter New Quiz Score ---")
        name = input("Enter student name: ").strip()
        subject = input("Enter subject: ").strip()
        
        if not name or not subject:
            print("❌ Name and Subject cannot be empty.")
            return

        try:
            # Input and validate Score (ValueError handling)
            score = self._get_validated_int_input("Enter score (0-100): ")
        except ValueError as e:
            print(f"🔴 INPUT ERROR: {e}")
            return
        
        record = {'Name': name, 'Subject': subject, 'Score': score}

        # Write to CSV file (appending mode 'a')
        try:
            # Check if file is new/empty to decide whether to write header
            file_exists = os.path.exists(self.file_path)
            write_header = not file_exists or os.path.getsize(self.file_path) == 0
            
            with open(self.file_path, 'a', newline='') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=self.header)
                
                if write_header:
                    writer.writeheader()
                    
                writer.writerow(record)
                
            print(f"✅ Score added for {name} in {subject}: {score}")
        except IOError as e:
            print(f"🔴 FILE ERROR: Could not write to {self.file_path}. {e}")


    def view_scores(self):
        """
        Reads all scores from the CSV file and displays them neatly.
        """
        print("\n--- All Recorded Scores ---")
        try:
            scores = []
            with open(self.file_path, 'r', newline='') as csvfile:
                reader = csv.DictReader(csvfile)
                scores = list(reader)
            
            if not scores:
                print("No scores recorded yet.")
                return

            # Print header
            print(f"{'Name':<20} | {'Subject':<15} | {'Score':<5}")
            print("-" * 43)
            
            for row in scores:
                # Handle case where a line might be corrupted or missing keys
                name = row.get("Name", "N/A")
                subject = row.get("Subject", "N/A")
                score = row.get("Score", "N/A")
                print(f"{name:<20} | {subject:<15} | {score:<5}")
                        
        except FileNotFoundError:
            print(f"❌ File not found. No scores have been saved yet to {self.file_path}.")
        except Exception as e:
            print(f"🔴 ERROR reading file: {e}")

    def search_score_by_name(self):
        """
        Searches the CSV file for scores belonging to a specific student name.
        """
        print("\n--- Search Student Score ---")
        search_name = input("Enter student name to search: ").strip()
        if not search_name:
            print("❌ Search name cannot be empty.")
            return

        found_scores = []
        try:
            with open(self.file_path, 'r', newline='') as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    # Case-insensitive search
                    if row.get('Name', '').strip().lower() == search_name.lower():
                        found_scores.append(row)
        
        except FileNotFoundError:
            print(f"❌ File not found. No scores have been saved yet to {self.file_path}.")
            return
        except Exception as e:
            print(f"🔴 ERROR searching file: {e}")
            return
            
        if found_scores:
            print(f"\n✅ Scores found for '{search_name}':")
            # Print search results header
            print(f"{'Subject':<15} | {'Score':<5}")
            print("-" * 23)
            for score_record in found_scores:
                 print(f"{score_record['Subject']:<15} | {score_record['Score']:<5}")
        else:
            print(f"❌ No scores found for student '{search_name}'.")

# --- 2. Main Application CLI ---

def main():
    """Runs the main command-line interface for the Quiz Score Manager."""
    manager = QuizScoreManager()
    
    while True:
        print("\n" + "="*50)
        print("         📝 QUIZ SCORE MANAGER 💯")
        print("="*50)
        print("1. Enter New Quiz Score")
        print("2. View All Stored Scores")
        print("3. Search Score by Student Name")
        print("Q. Exit")
        print("-" * 50)
        
        choice = input("Enter your choice: ").strip().lower()

        if choice == 'q':
            print(f"Data saved in {manager.file_path}. Goodbye!")
            sys.exit(0)
        
        elif choice == '1':
            manager.add_score()
            
        elif choice == '2':
            manager.view_scores()
            
        elif choice == '3':
            manager.search_score_by_name()
            
        else:
            print("❌ Invalid choice. Please select an option from 1-3 or 'Q'.")

if __name__ == "__main__":
    main()
