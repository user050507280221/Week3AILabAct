def check_borrowing(overdue_books, status):
    if overdue == "yes":
        return "Not allowed: overdue books"
    elif status == "suspended":
        return "Not allowed: suspended account"
    elif status == "active":
        return "Borrowing allowed"
    else:
        return "Invalid status input"


successful_borrowers = 0

while True:
    name = input("Enter student name: ")
    
    if name.lower() == "exit":
        break
        
    overdue_input = input("Does the student have overdue books? (yes/no): ")
    status_input = input("Enter borrower status (active/suspended): ")
    
    try:
        books_requested = int(input("How many books do you want to borrow?: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if books_requested <= 0:
        print("Invalid book count. Please try again.")
        continue

    result = check_borrowing(overdue_input, status_input)
    print(result)
    
    if result == "Borrowing allowed":
        if books_requested > 3:
            print("Warning: Maximum allowed is 3 books. Capped at 3.")
            actual_borrowed = 3
        else:
            actual_borrowed = books_requested
            
        print(f"Successfully borrowed {actual_borrowed} book(s).")
        successful_borrowers += 1
    else:
        print("Access denied.")

print(f"Total students successfully allowed to borrow books: {successful_borrowers}")