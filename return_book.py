from utils import issued_books, books
from fine import calculate_fine

def return_book():
    print("        -----RETURN BOOK-----       ")
    book_id = input("Enter book ID: ").upper()
    if book_id in issued_books:
        details = issued_books[book_id]
        days_used = int(input("Enter number of days used: "))
        allowed = details["days"]

        fine = calculate_fine(days_used, allowed)
        books[book_id] = {"name": details["name"]}
        del issued_books[book_id]

        print("  ========== RETURN SUMMARY ==========")
        print("  Book Name   :", details['name'])
        print("  Student     :", details['student'])
        print("  Issue Date  :", details['issue_date'])
        print("  Days Allowed:", allowed)
        print("  Days Used   :", days_used)
        if fine > 0:
            print("Book Returned LATE by", days_used - allowed, "day(s)!")
            print("Fine Amount : Rs.", fine)
        else:
            print("Book Returned on Time!")
            print("No Fine. Thank You", details['student'], "!")
    else:
        print("This Book ID Was Not Issued!")