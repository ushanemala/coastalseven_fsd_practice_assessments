
import json
import os

file_name = os.path.join(os.path.dirname(__file__), "books.json")


def load_books():
    try:
        with open(file_name, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_books(books):
    with open(file_name, "w") as file:
        json.dump(books, file, indent=4)


def add_book():
    books = load_books()

    book_id = input("Enter book ID: ")
    name = input("Enter book name: ")
    author = input("Enter author name: ")

    book = {
        "id": book_id,
        "name": name,
        "author": author,
        "issued": False
    }

    books.append(book)
    save_books(books)

    print("Book added successfully!")


def view_books():
    books = load_books()

    if len(books) == 0:
        print("No books available.")
    else:
        for book in books:
            print("\nBook ID:", book["id"])
            print("Book Name:", book["name"])
            print("Author:", book["author"])

            if book["issued"]:
                print("Status: Issued")
            else:
                print("Status: Available")


def search_book():
    books = load_books()
    book_id = input("Enter book ID to search: ")

    for book in books:
        if book["id"] == book_id:
            print("Book found!")
            print("Name:", book["name"])
            print("Author:", book["author"])
            return

    print("Book not found!")


def issue_book():
    books = load_books()
    book_id = input("Enter book ID to issue: ")

    for book in books:
        if book["id"] == book_id:
            if book["issued"]:
                print("Book is already issued.")
            else:
                book["issued"] = True
                save_books(books)
                print("Book issued successfully!")
            return

    print("Book not found!")


def return_book():
    books = load_books()
    book_id = input("Enter book ID to return: ")

    for book in books:
        if book["id"] == book_id:
            if book["issued"]:
                book["issued"] = False
                save_books(books)
                print("Book returned successfully!")
            else:
                print("This book was not issued.")
            return

    print("Book not found!")
