def check_borrowing(overdue_books, status):
    overdue_books = user_overdue_books_input.lower()
    status = book_status.lower()

    if "yes" in overdue_books:
        return 