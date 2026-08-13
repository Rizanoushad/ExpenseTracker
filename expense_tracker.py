import csv
import os
from datetime import datetime



FILE_NAME = "expenses.csv"

def initialize_file():

    if not os.path.exists(FILE_NAME):

        with open(FILE_NAME, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Date",
                "Category",
                "Amount",
                "Note"
            ])




def add_expense():
    

    print("\n ADD EXPENSE ")

    
    date = input("Enter date (YYYY-MM-DD): ").strip()

    
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format!")
        print("Please use YYYY-MM-DD.")
        return

    
    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty.")
        return

    
    category = category.title()

    
    try:

        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:

        print("Invalid amount!")
        print("Please enter a valid number.")
        return

    
    note = input("Enter note (optional): ").strip()


    try:

        with open(FILE_NAME, "a", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                date,
                category,
                f"{amount:.2f}",
                note
            ])

        print("\nExpense added successfully!")

    except IOError:

        print("Error while saving the expense.")




def view_expenses():
    

    print("\n ALL EXPENSES ")

    total = 0
    count = 0

    try:

        with open(FILE_NAME, "r", newline="") as file:

            reader = csv.DictReader(file)

            print(
                f"{'Date':<15}"
                f"{'Category':<18}"
                f"{'Amount':<15}"
                f"{'Note'}"
            )

            print("-" * 70)

            for row in reader:

                count += 1

                date = row["Date"]
                category = row["Category"]
                amount = float(row["Amount"])
                note = row["Note"]

                print(
                    f"{date:<15}"
                    f"{category:<18}"
                    f"₹{amount:<14.2f}"
                    f"{note}"
                )

                total += amount

    except FileNotFoundError:

        print("Expense file does not exist.")
        return

    except ValueError:

        print("Invalid data found in the CSV file.")
        return

    if count == 0:

        print("No expenses recorded yet.")
        return

    print("-" * 70)

    print(f"Total Amount Spent: ₹{total:.2f}")




def category_summary():
    """
    Calculate and display total spending
    for each category.
    """

    print("\n========== CATEGORY SUMMARY ==========")

    category_totals = {}

    try:

        with open(FILE_NAME, "r", newline="") as file:

            reader = csv.DictReader(file)

            for row in reader:

                category = row["Category"]
                amount = float(row["Amount"])

                if category in category_totals:

                    category_totals[category] += amount

                else:

                    category_totals[category] = amount

    except FileNotFoundError:

        print("Expense file does not exist.")
        return

    except ValueError:

        print("Invalid amount found in the CSV file.")
        return

    if not category_totals:

        print("No expenses recorded yet.")
        return

    print(f"\n{'Category':<20}{'Total Spent':>15}")
    print("-" * 35)

    for category, total in category_totals.items():

        print(
            f"{category:<20}"
            f"₹{total:>14.2f}"
        )

    print("-" * 35)




def main():
    
    initialize_file()

    while True:

        print("\n")
        print("=" * 40)
        print("          EXPENSE TRACKER")
        print("=" * 40)

        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Category-wise Summary")
        print("4. Exit")

        print("=" * 40)

        choice = input("Enter your choice (1-4): ").strip()

        
        if choice == "1":

            add_expense()

        
        elif choice == "2":

            view_expenses()

        
        elif choice == "3":

            category_summary()

        
        elif choice == "4":

            print("\nThank you for using Expense Tracker!")
            print("Goodbye!")
            break

        
        else:

            print("\nInvalid choice!")
            print("Please select a number between 1 and 4.")



if __name__ == "__main__":
    main()