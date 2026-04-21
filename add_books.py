from utils import books

def add():
    print("        -----ADD BOOK-----       ")
    book_id = input("Enter the Book ID to add: ").upper()
    book_name = input("Enter the Book name to add: ").upper()
    books[book_id] = {"name": book_name}
    print(f"Book Added: {book_name}")
    