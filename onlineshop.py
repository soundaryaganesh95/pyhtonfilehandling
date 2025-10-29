import sys
from typing import Dict, Any, Union

# --- 1. Custom Exceptions ---

class OutOfStockError(Exception):
    """Raised when the requested quantity exceeds the available stock."""
    pass

class InvalidPaymentError(Exception):
    """Raised when the payment amount is less than the cart total."""
    pass

# --- 2. Store Inventory and System Class ---

# Global variable representing the actual store stock and prices
# Format: {Product Name: [Price, Stock Quantity]}
STORE_INVENTORY: Dict[str, list] = {
    "Laptop": [1200.00, 5],
    "Mouse": [25.50, 20],
    "Keyboard": [75.00, 10],
    "Monitor": [350.99, 3],
    "Webcam": [45.00, 0] # Item used to demo OutOfStockError immediately
}

class ShoppingCartSystem:
    """Manages the shopping cart state and enforces store business rules."""
    
    def __init__(self, inventory: Dict[str, list]):
        self.inventory = inventory
        # Cart stores {product_name: quantity_in_cart}
        self.cart: Dict[str, int] = {}

    def display_inventory(self):
        """Prints the current store inventory."""
        print("\n--- Available Products (Stock) ---")
        for name, data in self.inventory.items():
            price, stock = data
            print(f"| {name:<10} | Price: ${price:7.2f} | Stock: {stock:3} |")
        print("-" * 40)

    def _get_float_input(self, prompt: str) -> float:
        """Helper to safely get a float input, raising ValueError on failure."""
        try:
            return float(input(prompt).strip())
        except ValueError:
            # Task: Handle ValueError for non-numeric input
            raise ValueError("Input must be a valid number.")

    def add_item(self, product_name: str, quantity_str: str):
        """
        Adds an item to the cart, handling KeyError, ValueError, and OutOfStockError.
        """
        print(f"\n-> Attempting to add '{product_name}'...")
        
        # 1. KeyError Handling (Product not in store)
        if product_name not in self.inventory:
            raise KeyError(f"Product '{product_name}' is not in the store inventory.")

        # 2. ValueError Handling (Quantity validation)
        try:
            quantity = int(quantity_str.strip())
            if quantity <= 0:
                 raise ValueError("Quantity must be a positive integer.")
        except ValueError:
            # Re-raise the exception with a more specific message if it was due to non-integer input
            raise ValueError("Quantity must be a whole number.")

        price, current_stock = self.inventory[product_name]
        
        # 3. Custom Exception: OutOfStockError
        if current_stock < quantity:
            raise OutOfStockError(f"Insufficient stock for {product_name}. Available: {current_stock}.")

        # Update cart
        self.cart[product_name] = self.cart.get(product_name, 0) + quantity
        
        # Update inventory stock (Critical: Must be done after validation)
        self.inventory[product_name][1] -= quantity
        
        print(f"✅ Added {quantity} x {product_name} to cart.")


    def remove_item(self, product_name: str):
        """
        Removes a product completely from the cart, handling KeyError.
        """
        print(f"\n-> Attempting to remove '{product_name}'...")
        
        # 1. KeyError Handling (Item not in cart to remove)
        if product_name not in self.cart:
            raise KeyError(f"Product '{product_name}' is not in your cart to remove.")
            
        removed_quantity = self.cart[product_name]
        
        # Return stock to inventory
        self.inventory[product_name][1] += removed_quantity
        
        # Remove from cart
        del self.cart[product_name]
        
        print(f"✅ Removed all {removed_quantity} x {product_name} from cart.")

    def get_cart_total(self) -> float:
        """Calculates the total cost of items in the cart."""
        total = 0.0
        for name, quantity in self.cart.items():
            price = self.inventory[name][0]
            total += price * quantity
        return total

    def view_cart(self):
        """Displays the current contents and total cost of the shopping cart."""
        total = self.get_cart_total()
        
        if not self.cart:
            print("\n🛒 Your cart is empty.")
            return

        print("\n--- Shopping Cart Contents ---")
        for name, quantity in self.cart.items():
            price = self.inventory[name][0]
            item_total = price * quantity
            print(f"| {name:<10} | Qty: {quantity:3} | Price: ${price:7.2f} | Subtotal: ${item_total:8.2f} |")
        print("-" * 40)
        print(f"TOTAL COST: ${total:,.2f}")
        print("-" * 40)
        
    def checkout(self):
        """
        Handles payment and finalizes the transaction, using ValueError and InvalidPaymentError.
        """
        cart_total = self.get_cart_total()
        
        if cart_total == 0:
            print("❌ Cannot checkout: Your cart is empty.")
            return

        print(f"\n--- Checkout ---")
        print(f"Your total is: ${cart_total:,.2f}")

        try:
            payment_amount = self._get_float_input("Enter payment amount: $")
            
            # 1. Custom Exception: InvalidPaymentError
            if payment_amount < cart_total:
                raise InvalidPaymentError(f"Payment of ${payment_amount:,.2f} is insufficient. Need ${cart_total:,.2f}.")
            
            change = payment_amount - cart_total
            print("\n" + "="*40)
            print("  TRANSACTION SUCCESSFUL!")
            print(f"  Amount Paid: ${payment_amount:,.2f}")
            print(f"  Change Due:  ${change:,.2f}")
            print("="*40)
            
            # Clear the cart after successful checkout
            self.cart = {}

        except ValueError as e:
            # 2. ValueError Handling (Caught from _get_float_input)
            print(f"🔴 PAYMENT FAILED: {e}")
        except InvalidPaymentError as e:
            print(f"🔴 PAYMENT FAILED: {e}")
        except Exception as e:
            print(f"🔴 UNEXPECTED ERROR during checkout: {e}")


# --- 3. Main Application CLI ---

def main():
    """Runs the main command-line interface for the shopping cart."""
    cart_system = ShoppingCartSystem(STORE_INVENTORY)
    
    while True:
        print("\n" + "="*50)
        print("          ONLINE SHOPPING CART SYSTEM")
        print("="*50)
        print("1. View Products")
        print("2. Add Item to Cart (Product name, Quantity)")
        print("3. Remove Item from Cart")
        print("4. View Cart")
        print("5. Checkout")
        print("Q. Exit")
        print("-" * 50)
        
        choice = input("Enter your choice: ").strip().lower()

        if choice == 'q':
            print("Thank you for shopping! Goodbye.")
            sys.exit(0)
        
        if choice == '1':
            cart_system.display_inventory()
            
        elif choice == '2':
            # Collect and validate product name and quantity
            product = input("Enter product name to add: ").strip()
            quantity_str = input("Enter quantity: ").strip()
            try:
                cart_system.add_item(product, quantity_str)
            except KeyError as e:
                # Catching KeyError for invalid product selection (Task Requirement)
                print(f"🔴 ADD FAILED (KeyError): {e}. Please choose from the available products.")
            except ValueError as e:
                # Catching ValueError for non-numeric/invalid quantity (Task Requirement)
                print(f"🔴 ADD FAILED (ValueError): {e}.")
            except OutOfStockError as e:
                # Catching Custom Exception for insufficient stock (Task Requirement)
                print(f"🔴 ADD FAILED (OutOfStockError): {e}.")
            
        elif choice == '3':
            product = input("Enter product name to remove completely: ").strip()
            try:
                cart_system.remove_item(product)
            except KeyError as e:
                # Catching KeyError for item not in cart
                print(f"🔴 REMOVE FAILED (KeyError): {e}.")
                
        elif choice == '4':
            cart_system.view_cart()
            
        elif choice == '5':
            cart_system.checkout()
            
        else:
            print("❌ Invalid choice. Please select an option from 1-5 or 'Q'.")

if __name__ == "__main__":
    main()
