import sys
import uuid
from typing import List, Dict, Any, Union

# --- 1. Custom Exceptions ---

class BookingFullError(Exception):
    """Custom exception raised when a requested seat type is fully booked."""
    pass

# --- 2. Seat Inventory Data ---

# Using a list of dictionaries to allow easy indexing for seat selection,
# which naturally facilitates IndexError handling.
SEAT_TYPES: List[Dict[str, Union[str, float, int]]] = [
    {"name": "Economy", "fare": 50.00, "capacity": 50, "booked": 0},
    {"name": "Business", "fare": 150.00, "capacity": 20, "booked": 0},
    {"name": "First Class", "fare": 300.00, "capacity": 5, "booked": 0}
]

# --- 3. Reservation System Class ---

class ReservationSystem:
    """Manages ticket bookings, cancellation, and view operations."""
    
    def __init__(self):
        # Create a deep copy of the seat data to ensure persistent changes per session
        self.seat_types = [seat.copy() for seat in SEAT_TYPES]
        # Stores active bookings: {ticket_id: {'name': str, 'dest': str, 'seat_type_index': int, 'fare': float}}
        self.bookings: Dict[int, Dict[str, Any]] = {}
        self.next_ticket_id = 1

    def display_seat_types(self):
        """Prints the available seat types, fares, and current stock."""
        print("\n--- Available Seat Types (Fares & Stock) ---")
        print("| Index | Type           | Fare    | Stock Left |")
        print("-" * 43)
        for i, seat in enumerate(self.seat_types):
            stock_left = seat['capacity'] - seat['booked']
            print(f"| {i + 1:<5} | {seat['name']:<14} | ${seat['fare']:<5.2f} | {stock_left:<10} |")
        print("-" * 43)

    def _get_validated_int_input(self, prompt: str) -> int:
        """Helper to safely get an integer input, raising ValueError on failure."""
        input_str = input(prompt).strip()
        try:
            return int(input_str)
        except ValueError:
            # Task: Handle ValueError for incorrect input format
            raise ValueError("Invalid input format. Please enter a whole number.")
            
    def book_ticket(self, name: str, destination: str, seat_type_index_str: str):
        """
        Books a ticket, handling ValueError, IndexError, and BookingFullError.
        """
        print("\n-> Attempting to book ticket...")
        
        # 1. ValueError Handling (Name validation)
        if not name.replace(" ", "").isalpha():
            raise ValueError("Invalid passenger name. Name must contain only letters.")

        # 2. ValueError and IndexError Handling (Seat type selection)
        try:
            # Validate input is an integer
            seat_index = self._get_validated_int_input(f"Using seat index input: {seat_type_index_str}") - 1 
            
            # Validate index exists (IndexError handling)
            selected_seat = self.seat_types[seat_index]

        except ValueError:
            # If _get_validated_int_input failed
            raise 
        except IndexError:
            # Task: Handle IndexError for selecting a non-existent seat
            max_index = len(self.seat_types)
            raise IndexError(f"Invalid seat type selection. Please choose an index between 1 and {max_index}.")

        # 3. Custom Exception: BookingFullError (Overbooking check)
        if selected_seat['booked'] >= selected_seat['capacity']:
            raise BookingFullError(f"Overbooking error: {selected_seat['name']} is fully booked.")

        # --- Successful Booking Logic ---
        
        # Update seat counts
        self.seat_types[seat_index]['booked'] += 1
        
        # Create booking record
        ticket_id = self.next_ticket_id
        self.bookings[ticket_id] = {
            'name': name,
            'dest': destination,
            'seat_type': selected_seat['name'],
            'fare': selected_seat['fare']
        }
        self.next_ticket_id += 1
        
        print("\n" + "="*40)
        print("  ✅ BOOKING SUCCESSFUL!")
        print(f"  Ticket ID: {ticket_id}")
        print(f"  Passenger: {name}")
        print(f"  Seat Type: {selected_seat['name']}")
        print(f"  Fare Paid: ${selected_seat['fare']:,.2f}")
        print("="*40)
        
    def cancel_ticket(self, ticket_id_str: str):
        """
        Cancels a ticket and returns the seat to inventory, handling ValueError and KeyError.
        """
        print("\n-> Attempting to cancel ticket...")
        
        # 1. ValueError Handling (Ticket ID validation)
        try:
            ticket_id = int(ticket_id_str.strip())
        except ValueError:
            raise ValueError("Invalid Ticket ID. Please enter a numerical ID.")

        # 2. KeyError Handling (Ticket not found)
        if ticket_id not in self.bookings:
            # Using KeyError for a non-existent ticket ID in the bookings dictionary
            raise KeyError(f"Ticket ID {ticket_id} not found in the reservation system.")

        # --- Cancellation Logic ---
        
        booking_record = self.bookings.pop(ticket_id)
        seat_type_name = booking_record['seat_type']
        
        # Return seat to inventory
        for seat in self.seat_types:
            if seat['name'] == seat_type_name:
                seat['booked'] -= 1
                break
                
        print(f"✅ Cancellation successful for Ticket ID {ticket_id} (Passenger: {booking_record['name']}). Seat returned to inventory.")

    def view_tickets(self):
        """Displays all current reservations."""
        if not self.bookings:
            print("\n🎫 No active reservations found.")
            return

        print("\n--- Active Reservations ---")
        
        # Print a simple header
        print(f"| {'ID':<5} | {'Name':<15} | {'Destination':<15} | {'Seat Type':<15} | {'Fare':<8} |")
        print("-" * 65)

        for ticket_id, record in self.bookings.items():
            print(
                f"| {ticket_id:<5} | {record['name'][:15]:<15} | {record['dest'][:15]:<15} | "
                f"{record['seat_type']:<15} | ${record['fare']:<6.2f} |"
            )
        print("-" * 65)

# --- 4. Main Application CLI ---

def main():
    """Runs the main command-line interface for the Railway Reservation System."""
    reservation_system = ReservationSystem()
    
    while True:
        print("\n" + "="*60)
        print("          🚂 RAILWAY RESERVATION SYSTEM 🎫")
        print("="*60)
        print("1. View Available Seat Types")
        print("2. Book a Ticket")
        print("3. Cancel a Ticket")
        print("4. View All Bookings")
        print("Q. Exit")
        print("-" * 60)
        
        choice = input("Enter your choice: ").strip().lower()

        if choice == 'q':
            print("Thank you for using the reservation system. Have a safe journey!")
            sys.exit(0)
        
        elif choice == '1':
            reservation_system.display_seat_types()
            
        elif choice == '2':
            # Collect data for booking
            name = input("Enter passenger name: ").strip()
            destination = input("Enter destination: ").strip()
            # Note: We pass the raw string input for seat index to handle ValueError inside the method
            seat_index_str = input("Enter seat type index (1, 2, or 3): ").strip()
            
            # --- Exception Handling Block for Booking ---
            try:
                reservation_system.book_ticket(name, destination, seat_index_str)
            except ValueError as e:
                # Catching ValueError for invalid name or non-numeric seat index
                print(f"🔴 BOOKING FAILED (ValueError): {e}")
            except IndexError as e:
                # Catching IndexError for seat type out of range
                print(f"🔴 BOOKING FAILED (IndexError): {e}")
            except BookingFullError as e:
                # Catching Custom Exception for overbooking
                print(f"🔴 BOOKING FAILED (BookingFullError): {e}")
            
        elif choice == '3':
            # Collect data for cancellation
            ticket_id_str = input("Enter Ticket ID to cancel: ").strip()
            
            # --- Exception Handling Block for Cancellation ---
            try:
                reservation_system.cancel_ticket(ticket_id_str)
            except ValueError as e:
                # Catching ValueError for non-numeric input
                print(f"🔴 CANCELLATION FAILED (ValueError): {e}")
            except KeyError as e:
                # Catching KeyError for non-existent ticket ID
                print(f"🔴 CANCELLATION FAILED (KeyError): {e}")
                
        elif choice == '4':
            reservation_system.view_tickets()
            
        else:
            print("❌ Invalid choice. Please select an option from 1-4 or 'Q'.")

if __name__ == "__main__":
    main()
