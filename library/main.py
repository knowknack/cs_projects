import csv
from datetime import date, datetime

BOOK_FILE = "books.csv"
BORROWER_FILE = "borrowers.csv"
ISSUE_FILE = "issued_books.csv"


def write_row(file_name, row):
    with open(file_name, "a", newline="") as f1:
        cv = csv.writer(f1)
        cv.writerow(row)


def update_file(file_name, rows):
    with open(file_name, "w", newline="") as f1:
        csv.writer(f1).writerows(rows)


# returns data in form of list[list[str]]
def read_file(file_name):
    try:
        with open(file_name, "r", newline="") as f1:
            return list(csv.reader(f1))
    except FileNotFoundError:
        print("File not found")
        return []


# returns row or None
def find_row(file_name, index, value):
    rows = read_file(file_name)
    for row in rows:
        if row[index] == value:
            return row
    return None


def print_table(heading, rows):
    # determining the width of each column
    col_widths = []
    for header in range(len(heading)):
        max_len = len(heading[header])
        for row in rows:
            if header < len(row):
                max_len = max(max_len, len(row[header]))
        col_widths.append(max_len + 2)  # padding

    # add headers
    print()
    for i in range(len(heading)):
        print(heading[i].ljust(col_widths[i]), end="")
    print()

    # add separator
    for width in col_widths:
        print("-" * width, end="")
    print()

    # add each data row
    for row in rows:
        for i in range(len(row)):
            print(row[i].ljust(col_widths[i]), end="")
        print()


# --------------------------------
# Book Management
# --------------------------------
def add_books():
    name = input("\nEnter the book name: ")
    author = input("Enter the author name: ")
    year = input("Enter the publication year: ")
    isbn = input("Enter the ISBN: ")
    genre = input("Enter the genre: ")
    total_books = input("Enter the total amount of books: ")

    books = read_file(BOOK_FILE)
    for book in books:
        if book[3] != isbn:
            continue
        print("Book's ISBN already exists.")
        return

    book = [name, author, year, isbn, genre, total_books, total_books]
    write_row(BOOK_FILE, book)
    print("Book added successfully.")


def search_book_by(field):
    fields = ["Name", "Author", "Year", "ISBN", "Genre"]
    index = fields.index(field)
    field_value = input("Enter the " + field + ": ").lower()
    new = []
    books = read_file(BOOK_FILE)
    for book in books:
        if field_value in book[index].lower():
            new.append(book)

    heading = ["Name", "Author", "Year", "ISBN", "Genre", "Total Books", "Available"]
    if new:
        print_table(heading, new)
    else:
        print("No books found with the given field_value: " + field_value)


def search_books():
    print("\n1. Search book by keyword")
    print("2. Search book by author")
    print("3. Search book by year")
    print("4. Search book by ISBN")
    print("5. Search book by genre")
    print("0. Return to menu\n")

    choice = input("Enter choice: ")

    if choice == "0":
        return

    category = ["Name", "Author", "Year", "ISBN", "Genre"]
    for i in range(len(category)):
        if choice != str(i + 1):
            continue
        search_book_by(category[i])
        return

    print("Invalid choice.")


def display_all_books():
    heading = ["Name", "Author", "Year", "ISBN", "Genre", "Total Books", "Availables"]
    books = read_file(BOOK_FILE)
    print_table(heading, books)


def update_books():
    isbn = input("Enter the ISBN of the book to update: ")
    books = read_file(BOOK_FILE)

    for book in books:
        if book[3] != isbn:
            continue
        print("Press Enter to keep old value.")
        values = ["Name", "Author", "Year", "ISBN", "Genre", "Total Books"]
        for i in range(len(values)):
            book[i] = input(values[i] + ": ") or book[i]
        book[6] = book[5]
        update_file(BOOK_FILE, books)
        print("Book updated.")
        return

    print("Book not found.")


def delete_books():
    isbn = input("Enter the ISBN of the book to delete: ")
    books = read_file(BOOK_FILE)
    book = find_row(BOOK_FILE, 3, isbn)

    if book:
        books.remove(book)
        print("Book deleted successfully.")
        update_file(BOOK_FILE, books)
        return

    print("Book not found with the given ISBN.")


# --------------------------------
# Borrower Management
# --------------------------------
def get_latest_borrower_id():
    borrowers = read_file(BORROWER_FILE)
    if borrowers == []:
        return 0
    return int(borrowers[-1][0])


def add_borrower():
    id = str(get_latest_borrower_id() + 1)
    print("\nBorrower ID:", id)

    name = input("Enter the borrower name: ")
    age = input("Enter the borrower age: ")
    phone_no = input("Enter the borrower phone number: ")
    address = input("Enter the borrower address: ")

    student_data = [id, name, age, phone_no, address]
    write_row(BORROWER_FILE, student_data)
    print("Borrower added successfully.")


def display_borrowers():
    heading = ["ID", "Name", "Age", "Phone Number", "Address"]
    borrowers = read_file(BORROWER_FILE)
    print_table(heading, borrowers)


def update_borrower():
    id = input("Enter the ID of the borrower to update: ")
    borrowers = read_file(BORROWER_FILE)

    for borrower in borrowers:
        if borrower[0] != id:
            continue
        print("Press Enter to keep old value.")
        values = ["Name", "Age", "Phone Number", "Address"]
        for i in range(len(values)):
            new = input(values[i] + ": ")
            borrower[i + 1] = new or borrower[i + 1]

        update_file(BORROWER_FILE, borrowers)
        print("Borrower updated.")
        return

    print("Borrower not found.")


# --------------------------------
# Issue related functions
# --------------------------------
def update_book_availability(isbn, available_books):
    books = read_file(BOOK_FILE)
    for book in books:
        # [name, author, year, isbn, genre, total_books, available_books]
        if book[3] != isbn:
            continue
        book[6] = str(available_books)
        update_file(BOOK_FILE, books)


def issue_book():
    isbn = input("Enter the book ISBN: ")
    current_isbn = find_row(BOOK_FILE, 3, isbn)
    borrower_id = input("Enter the borrower ID: ")
    current_id = find_row(BORROWER_FILE, 0, borrower_id)

    if current_isbn is None:
        print("\nNo book found.\n")
        return
    elif current_id is None:
        print("\nNo borrower found.\n")
        return

    available_books = int(current_isbn[6])
    if available_books <= 0:
        print("\nNo copies of the book are available.\n")
        return

    update_book_availability(isbn, available_books - 1)
    current_date = str(date.today())
    write_row(ISSUE_FILE, [isbn, borrower_id, current_date])
    print("\nBook issued successfully.\n")


# returns a list[list[str]] of overdue borrowers
def overdue_fees_borrowers():
    details = read_file(ISSUE_FILE)
    overdue_borrowers = []
    today = date.today()

    # [isbn, borrower_id, current_date]
    for row in details:
        issue_date = datetime.strptime(row[2], "%Y-%m-%d").date()
        days = (today - issue_date).days - 14  # 14 is the grace period
        if days > 0:
            overdue_borrowers.append([row[1], str(days * 10), str(days)])

    return overdue_borrowers


def return_book():
    isbn = input("Enter the book ISBN: ")
    borrower_id = input("Enter the borrower ID: ")
    current_isbn = find_row(BOOK_FILE, 3, isbn)
    current_id = find_row(BORROWER_FILE, 0, borrower_id)

    if current_isbn is None or current_id is None:
        print("\nNo book found.\n")
        return

    available_books = int(current_isbn[6])
    update_book_availability(isbn, available_books + 1)

    details = read_file(ISSUE_FILE)
    overdue_borrowers = overdue_fees_borrowers()

    for row in details:
        # [isbn, borrower_id, issue_date]
        if row[0] != isbn or row[1] != borrower_id:
            continue
        details.remove(row)
        update_file(ISSUE_FILE, details)

        for i in overdue_borrowers:
            # [borrower_id, total_fees, overdue_days]
            if i[0] != borrower_id:
                continue
            print("Overdue fees: ", i[1], " Rupee")
            break

        print("\nBook returned successfully.\n")
        return
    else:
        print("\nNo book found with the given ISBN and borrower ID.\n")
        return


def display_issued_books():
    heading = ["Book ISBN", "ID", "Issue Date"]
    details = read_file(ISSUE_FILE)
    print_table(heading, details)


def display_overdue_borrowers():
    overdue_borrowers = overdue_fees_borrowers()
    heading = ["ID", "Overdue Fees", "Overdue Days"]
    print_table(heading, overdue_borrowers)


# --------------------------------
# Menus
# --------------------------------
def book_menu():
    while True:
        print("\n-----------------------------\n")
        print("1. Add a book")
        print("2. Search for a book")
        print("3. Display all books")
        print("4. Delete a book")
        print("5. Update book details")
        print("0. Exit program")
        print("\n-----------------------------\n")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_books()
        elif choice == "2":
            search_books()
        elif choice == "3":
            display_all_books()
        elif choice == "4":
            delete_books()
        elif choice == "5":
            update_books()
        elif choice == "0":
            return


def borrower_menu():
    while True:
        print("\n-----------------------------\n")
        print("1. Add a borrower")
        print("2. Display all borrowers")
        print("3. Update borrower details")
        print("0. Exit program")
        print("\n-----------------------------\n")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_borrower()
        elif choice == "2":
            display_borrowers()
        elif choice == "3":
            update_borrower()
        elif choice == "0":
            return


def main_menu():
    while True:
        print("\n------------------------------------------------------\n")
        print("******* MENU *******")
        print("1. Book menu")
        print("2. Borrower menu")
        print("3. Issue a book")
        print("4. Return a book")
        print("5. Display issued books")
        print("6. Display all borrowers with overdue fees")
        print("0. Exit program")
        print("\n------------------------------------------------------\n")

        choice = input("Enter your choice: ")

        if choice == "1":
            book_menu()
        elif choice == "2":
            borrower_menu()
        elif choice == "3":
            issue_book()
        elif choice == "4":
            return_book()
        elif choice == "5":
            display_issued_books()
        elif choice == "6":
            display_overdue_borrowers()
        elif choice == "0":
            print("\nExiting the program.\n")
            break
        else:
            print("\nInvalid choice.\n")


main_menu()
