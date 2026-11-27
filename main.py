FILE_NAME = "books.txt"

def add_book():
    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")
    publisher = input("Enter Publisher: ")

    with open(FILE_NAME, "a") as file:
        file.write(f"{book_id},{title},{author},{publisher}\n")

    print("Book added successfully!")


def display_books():
    try:
        with open(FILE_NAME, "r") as file:
            books = file.readlines()

            if not books:
                print("No books available.")
            else:
                print("Library Catalogue")
                for book in books:
                    print(book.strip().replace(",", " | "))

    except FileNotFoundError:
        print("No book records found.")

def search_by_title():
    title = input("Enter book title to search: ").lower()
    found = False

    try:
        with open(FILE_NAME, "r") as file:
            for book in file:
                details = book.strip().split(",")

                if title in details[1].lower():
                    print("Book Found:", details)
                    found = True

        if not found:
            print("Book not found.")

    except FileNotFoundError:
        print("No book records found.")

def search_by_author():
    author = input("Enter author name to search: ").lower()
    found = False

    try:
        with open(FILE_NAME, "r") as file:
            for book in file:
                details = book.strip().split(",")

                if author in details[2].lower():
                    print("Book Found:", details)
                    found = True

        if not found:
            print("Book not found.")

    except FileNotFoundError:
        print("No book records found.")

def generate_report():
    try:
        with open(FILE_NAME, "r") as file:
            books = file.readlines()

        total_books = len(books)
        print("Library Report")
        print("Total Number of Books:", total_books)

    except FileNotFoundError:
        print("No book records found.")
        print("Total Number of Books: 0")
        
while True:
    print("LIBRARY CATALOGUE SYSTEM")
    print("1. Add Book")
    print("2. Display All Books")
    print("3. Search Book by Title")
    print("4. Search Book by Author")
    print("5. Generate Report")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        display_books()

    elif choice == "3":
        search_by_title()

    elif choice == "4":
        search_by_author()

    elif choice == "5":
        generate_report()

    elif choice == "6":
        print("Exiting")
        break

    else:
        print("Invalid choice")

