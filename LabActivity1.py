def check_borrowing(overdue_books, status):
    if overdue_books:
        return " Not allowed: overdue books"
    elif status == "suspended":
        return "not allowed: suspended"
    elif status == "active":
        return "borrowing allowed"
    else:
        return "unsupported status"
    
allowed_students = []
overdue_count = 0
suspended_count = 0
successful_borrowers = 0

while True:
    user_name = input("Enter your name or (exit to quit): ").strip()

    if user_name == "exit":
        break

    overdue_input = input("Do you have overdue books? (yes/no): ").strip().lower()
    status_input = input("enter your borrower status (active or suspended): ").strip().lower()
    
    has_overdue = overdue_input == "yes"
    result = check_borrowing(has_overdue, status_input)

    if result == "borrowing allowed":
        book_num = int(input("how many books do you want to borrow?"))

        if book_num <= 0:
            print(user_name + "no books requested, nothing borrowed")
        else:
            if book_num >= 3:
                print(user_name + "you asked for too many, only 3 is allowed")
                book_num = 3

            allowed_students.append(user_name)
            successful_borrowers += 1
           
            print(user_name + "borrowing allowed for " + str(book_num) + " book(s)")

    elif result == "not allowed: overdue books":
        overdue_count += 1
        print(user_name + "not allowed, has overdue books")

    elif result == "not allowed: suspended":
        suspended_count += 1
        print(user_name + "not allowed, account suspended")

    else:
        print(user_name + "usupported status, not added")

    print()
    print("students allowed to borrow:", allowed_students)
    print("students blocked for overdue books:", overdue_count)
    print("students blocked for suspension:", suspended_count)
    print()
    print("session ended")
    print("total of borrowers who successfully borrowed books:", successful_borrowers)




    # answers in the questions section:
    # 6. the python is case sensitive, so the "yes" == "yes" is false already. so without handling this, a student 
    # typinh "yes" would be treated as a "no".

    # 7. if aliah checked the status first, some of the active students with overdue books will pass the status check and need a sseperate overdue check

    # 8. its not  valid since its 0. so its not a meaningful borrowing request.