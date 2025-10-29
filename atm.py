import sys

# --- 1. Custom Exception ---
class InsufficientBalanceError(Exception):
    """Custom exception raised when a withdrawal exceeds the available balance."""
    def __init__(self, message, balance, withdrawal_amount):
        self.message = message
        self.balance = balance
        self.withdrawal_amount = withdrawal_amount
        super().__init__(self.message)

# --- 2. BankAccount Class ---
class BankAccount:
    """Represents a simple bank account."""
    def __init__(self, initial_balance=1000.00):
        # Start with a predefined initial balance
        self._balance = initial_balance
        print(f"🏦 Account initialized successfully with a starting balance of: ${self._balance:,.2f}")

    def check_balance(self):
        """Displays the current account balance."""
        print(f"\n💰 Current Balance: ${self._balance:,.2f}")

    def deposit(self, amount):
        """
        Adds funds to the account.
        Raises ValueError for negative or non-numeric input.
        """
        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError("Deposit amount must be positive.")
            
            self._balance += amount
            print(f"\n✅ Deposit successful! Deposited: ${amount:,.2f}")
            self.check_balance()
        except ValueError as e:
            # Catches both non-numeric input and non-positive value errors
            print(f"\n❌ Invalid Deposit: {e}")

    def withdraw(self, amount):
        """
        Removes funds from the account.
        Raises ValueError for negative or non-numeric input.
        Raises InsufficientBalanceError if funds are low.
        """
        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError("Withdrawal amount must be positive.")
            
            if amount > self._balance:
                raise InsufficientBalanceError(
                    f"Transaction denied: Withdrawal (${amount:,.2f}) exceeds current balance (${self._balance:,.2f}).",
                    self._balance, amount
                )
            
            self._balance -= amount
            print(f"\n✅ Withdrawal successful! Withdrew: ${amount:,.2f}")
            self.check_balance()

        except ValueError:
            print("\n❌ Invalid Input: Please enter a valid numerical amount.")
        except InsufficientBalanceError as e:
            # Catches the custom exception
            print(f"\n🔴 ERROR: {e.message}")

# --- 3. Main CLI Functions ---

def get_valid_input(prompt):
    """Helper function to get user input for amounts."""
    while True:
        user_input = input(prompt).strip()
        if user_input.lower() == 'q':
            return None
        try:
            # Attempt to convert to float (will be handled by deposit/withdraw if necessary)
            float(user_input)
            return user_input
        except ValueError:
            # Handle non-numeric input here to ensure proper value is passed to methods
            print("❌ Invalid input. Please enter a number (or 'q' to cancel).")
            continue


def main():
    """Runs the main command-line interface for the ATM Simulator."""
    # Initialize the BankAccount
    account = BankAccount(initial_balance=1500.00)
    
    print("\n--- 🏧 Welcome to the Simple ATM Simulator ---")
    
    while True:
        print("\n*** ATM Main Menu ***")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == '1':
            account.check_balance()

        elif choice == '2':
            amount_input = get_valid_input("Enter deposit amount (or 'q' to cancel): $")
            if amount_input is not None:
                account.deposit(amount_input)

        elif choice == '3':
            amount_input = get_valid_input("Enter withdrawal amount (or 'q' to cancel): $")
            if amount_input is not None:
                account.withdraw(amount_input)

        elif choice == '4':
            print("\nThank you for using the ATM. Have a nice day! 👋")
            sys.exit(0) # Use sys.exit to properly close

        else:
            print("Invalid choice. Please enter a number from 1 to 4.")

if __name__ == "__main__":
    main()
