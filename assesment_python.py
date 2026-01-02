# RentTrack - Library Book Rental System

rentals = []
LATE_FEE_PER_DAY = 10

# Function to rent a book
def rent_book():
    customer = input("Enter customer name: ")
    book = input("Enter book title: ")
    rent_date = int(input("Enter rental date (day number): "))
    due_date = int(input("Enter expected return date (day number): "))

    rental = {
        "customer": customer,
        "book": book,
        "rent_date": rent_date,
        "due_date": due_date
    }

    rentals.append(rental)
    print("\nBook rented successfully!\n")


# Function to return a book
def return_book():
    customer = input("Enter customer name: ")
    book = input("Enter book title: ")

    for rental in rentals:
        if rental["customer"] == customer and rental["book"] == book:
            return_date = int(input("Enter actual return date (day number): "))

            late_days = return_date - rental["due_date"]
            late_fee = 0

            if late_days > 0:
                late_fee = late_days * LATE_FEE_PER_DAY

            print("\n----- RENTAL RECEIPT -----")
            print("Customer Name :", rental["customer"])
            print("Book Title    :", rental["book"])
            print("Rent Date     :", rental["rent_date"])
            print("Due Date      :", rental["due_date"])
            print("Return Date   :", return_date)
            print("Late Fee (₹)  :", late_fee)
            print("-------------------------\n")

            rentals.remove(rental)
            return

    print("\nNo matching rental record found!\n")


# Main menu loop
while True:
    print("===== RentTrack Menu =====")
    print("1. Rent a Book")
    print("2. Return a Book")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        rent_book()
    elif choice == "2":
        return_book()
    elif choice == "3":
        print("Exiting RentTrack. Thank you!")
        break
    else:
        print("Invalid choice! Try again.\n")
