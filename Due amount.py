"""
Simple program to calculate the due amount after paying a bill.

Usage:
$ python calculate_due.py
Enter total bill amount: 50
Enter amount paid: 20
Amount due: $30.00

If the paid amount is greater than the bill, the program shows change to return.
"""

def calculate_due(bill_amount, paid_amount):
    """
    Calculate how much is still due (positive) or how much change to return (negative).
    Returns a float rounded to 2 decimal places.
    """
    due = round(bill_amount - paid_amount, 2)
    return due

def format_currency(amount):
    """Format a number as currency with 2 decimals and a dollar sign."""
    return f"${amount:,.2f}"

def main():
    try:
        bill_str = input("Enter total bill amount: ").strip()
        paid_str = input("Enter amount paid: ").strip()

        bill = float(bill_str)
        paid = float(paid_str)

        due = calculate_due(bill, paid)

        if due > 0:
            print("Amount due:", format_currency(due))
        elif due < 0:
            print("Change to return:", format_currency(-due))
        else:
            print("All paid. No amount due.")
    except ValueError:
        print("Invalid input. Please enter numeric amounts like 12.50")

if __name__ == "__main__":
    main()