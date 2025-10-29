import os
import sys

# --- Configuration ---
DATA_FILE = "tasks.txt"
TASKS = [] # Global list to hold the tasks in memory

# --- 1. File Handling Functions ---

def load_tasks():
    """Loads tasks from the DATA_FILE into the global TASKS list."""
    global TASKS
    TASKS = [] # Ensure list is empty before loading
    
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as f:
                # Read all lines, remove leading/trailing whitespace, and filter out empty lines
                TASKS = [line.strip() for line in f if line.strip()]
            print(f"✅ Loaded {len(TASKS)} tasks from {DATA_FILE}.")
        except IOError as e:
            print(f"🔴 ERROR: Could not read {DATA_FILE}. Starting with empty list. ({e})")
    else:
        print(f"⚠️ {DATA_FILE} not found. Starting with an empty task list.")

def save_tasks():
    """Writes the current tasks from the global TASKS list back to the DATA_FILE."""
    global TASKS
    try:
        with open(DATA_FILE, 'w') as f:
            for task in TASKS:
                f.write(task + '\n')
        print(f"✅ Saved {len(TASKS)} tasks to {DATA_FILE}.")
    except IOError as e:
        print(f"🔴 ERROR: Could not write to {DATA_FILE}. Changes not saved. ({e})")

# --- 2. Task Management Functions ---

def add_task():
    """Prompts the user for a new task and adds it to the list."""
    task_description = input("Enter the new task description: ").strip()
    if task_description:
        global TASKS
        TASKS.append(task_description)
        print(f"✅ Task '{task_description}' added.")
    else:
        print("❌ Task description cannot be empty.")

def view_tasks():
    """Displays all tasks with their corresponding index number."""
    global TASKS
    if not TASKS:
        print("\n🎉 Your to-do list is empty! No tasks remaining.")
        return

    print("\n--- 📝 Current To-Do List ---")
    for index, task in enumerate(TASKS, 1):
        print(f"  {index}. {task}")
    print("-" * 30)

def remove_task():
    """Prompts the user for a task number and removes it."""
    view_tasks()
    if not TASKS:
        return

    while True:
        try:
            task_num_input = input("Enter the number of the task to remove (or 'q' to cancel): ").strip()
            if task_num_input.lower() == 'q':
                return
            
            task_index = int(task_num_input) - 1 # Convert 1-based index to 0-based
            
            if 0 <= task_index < len(TASKS):
                removed_task = TASKS.pop(task_index)
                print(f"🗑️ Removed task: '{removed_task}'")
                break
            else:
                print(f"❌ Invalid number. Please enter a number between 1 and {len(TASKS)}.")
        except ValueError:
            print("❌ Invalid input. Please enter a number or 'q'.")

# --- 3. Main CLI Application ---

def main():
    """Runs the main command-line interface for the Task Manager."""
    
    # Load tasks at startup
    load_tasks()
    
    print("\n--- ✅ Simple To-Do List Manager ---")
    
    while True:
        print("\n*** Main Menu ***")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Remove Task (by number)")
        print("4. Save & Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == '1':
            add_task()
        elif choice == '2':
            view_tasks()
        elif choice == '3':
            remove_task()
        elif choice == '4':
            save_tasks()
            print("\nShutting down. Goodbye! 👋")
            sys.exit(0)
        else:
            print("❌ Invalid choice. Please enter a number from 1 to 4.")

if __name__ == "__main__":
    main()
