from utils import books, issued_books

def issue():
    print("        -----ISSUE BOOK-----       ")
    book_id = input("Enter Book ID: ").upper()
    if book_id in books:
        student_name = input("Enter Student Name: ").upper()
        date = input("Enter Issue Date (DD-MM-YYYY): ")
        days = int(input("Enter number of days alloted: "))
        issued_book = {
            "name": books[book_id]["name"],
            "student": student_name,
            "issue_date": date,
            "days": days
        }
        del books[book_id]
        issued_books[book_id] = issued_book
        print("Book Issued Successfully")
        print("")
        print("Student Name:",student_name)
        print("Book Name:",issued_book['name'])
        print("Issue Date:",issued_book['issue_date'])
        print("Days alloted:",issued_book['days'])
        print("")
        print("Fine Notice")
        print("  ┌─────────────────────────────────┐")
        print("  │ Week 1 : Rs. 10  per day/book   │")
        print("  │ Week 2 : Rs. 20  per day/book   │")
        print("  │ Week 3 : Rs. 60  per day/book   │")
        print("  │ Week 4 : Rs. 240 per day/book   │")
        print("  │ Fine applies after allotted days│")
        print("  └─────────────────────────────────┘")

    else:
        print("Book not available")
