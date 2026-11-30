# Level 3: Advanced 
# Library Management System: Create "Book" and "Library" classes. Implement adding, searching, borrowing, and returning books. Use inheritance, encapsulation, and JSON file handling to store book records

import json
import os


FILE_NAME = "books.json"


class Book:

    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author

    def display_info(self):
        print("Book ID:", self.book_id)
        print("Title:", self.title)
        print("Author:", self.author)


class LibraryBook(Book):

    def __init__(self, book_id, title, author):
        super().__init__(book_id, title, author)
        self.__is_borrowed = False

    def borrow_book(self):
        if self.__is_borrowed:
            raise ValueError("Book is already borrowed.")

        self.__is_borrowed = True
        print("Book borrowed successfully.")

    def return_book(self):
        if not self.__is_borrowed:
            raise ValueError("Book was not borrowed.")

        self.__is_borrowed = False
        print("Book returned successfully.")

    def display_info(self):
        super().display_info()
        status = "Borrowed" if self.__is_borrowed else "Available"
        print("Status:", status)

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "is_borrowed": self.__is_borrowed
        }


class Library:

    def __init__(self):
        self.books = []
        self.load_books()

    def add_book(self, book):
        if self.search_book(book.book_id):
            raise ValueError("Book ID already exists.")

        self.books.append(book)
        self.save_books()
        print("Book added successfully.")

    def search_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                return book

        return None

    def borrow_book(self, book_id):
        book = self.search_book(book_id)

        if book is None:
            raise ValueError("Book not found.")

        book.borrow_book()
        self.save_books()

    def return_book(self, book_id):
        book = self.search_book(book_id)

        if book is None:
            raise ValueError("Book not found.")

        book.return_book()
        self.save_books()

    def display_books(self):
        if not self.books:
            print("No books available.")
            return

        for book in self.books:
            print("\n----------------")
            book.display_info()

    def save_books(self):
        data = [book.to_dict() for book in self.books]

        with open(FILE_NAME, "w") as file:
            json.dump(data, file, indent=4)

    def load_books(self):
        if not os.path.exists(FILE_NAME):
            return

        try:
            with open(FILE_NAME, "r") as file:
                data = json.load(file)

            for item in data:
                book = LibraryBook(
                    item["book_id"],
                    item["title"],
                    item["author"]
                )

                if item["is_borrowed"]:
                    book.borrow_book()

                self.books.append(book)

        except (json.JSONDecodeError, KeyError, TypeError) as error:
            print("Could not load book records:", error)


library = Library()

while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Search Book")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Display All Books")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            book_id = input("Enter book ID: ")
            title = input("Enter book title: ")
            author = input("Enter author name: ")

            book = LibraryBook(book_id, title, author)
            library.add_book(book)

        elif choice == 2:
            book_id = input("Enter book ID: ")
            book = library.search_book(book_id)

            if book:
                book.display_info()
            else:
                print("Book not found.")

        elif choice == 3:
            book_id = input("Enter book ID: ")
            library.borrow_book(book_id)

        elif choice == 4:
            book_id = input("Enter book ID: ")
            library.return_book(book_id)

        elif choice == 5:
            library.display_books()

        elif choice == 6:
            print("Thank you for using the library system.")
            break

        else:
            print("Invalid choice.")

    except ValueError as error:
        print("Error:", error)


