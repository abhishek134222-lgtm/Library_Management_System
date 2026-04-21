from utils import books, issued_books
def show():
    print("        --------SHOW BOOKS-------        ")
    if len(books)==0:   print("Book not available")
    else:
        for book_id, details in books.items():
            print("ID :",book_id)
            print("Name :",details["name"])

    
    print("         -------Issued Books-----        ")

    if len(issued_books) == 0:
        print("No books currently issued.")
    else:
        for book_id, details in issued_books.items():
            print("ID :",book_id)
            print("Name :",details["name"])
            print("Student Name :",details["student"])
            print("Issue Date :",details["issue_date"])
            print("Days alloted :",details["days"]) 