# '''   
# a = 42
# b = 3.14
# c = 'Hello'
# d = [1,2,3]
# e= {'x':10}
# f = True
# g =None

# print( type(a), type(b), type(c), type(d), type(f), type(g))

# score_text = "85"
# score_number = int(score_text)
# print(score_number + 10)

# a = 10
# b = 3

# print(a + b)
# print(a - b)
# print(a * b)
# print(a / b)
# print(a // b)
# print(a % b)
# print(a ** b)


# x = 18
# y = 20

# print(x==y)
# print(x < y and x > 10)
# print(not (x == y))

# grade = 78

# if grade >= 90:
#     print("Excellent")
# elif grade >=75:
#     print("Passed")
# else:
#     print("Need Improvement")


# weather = "rain"
# has_umbrella = False

# if weather == "rain":
#     if has_umbrella:
#         print("You are covered")
#     else:
#         print("You might get wet")
# else:
#     print("enjoy the sunshine")


# fruits = ['apple', 'banana', 'mango']

# for fruit in fruits:
#     print("i like", fruit)


# for i in range (1,10):
#     print("count:", i)

# attempts = 0

# while attempts < 3:
#     print("Attempt number", attempts +1)
#     attempts += 1


# score = [88, 92, 79, 95]

# print(score[0])
# print(score[-1])
# score.append(100)
# print(len(score))
# print(sum(score) / len(score))

# for scores in score:
#     if scores >= 90:
#         print(scores, "is a high score")


# student = {
#     "name" : "Ana",
#     "age" : 21,
#     "grades": [88,89,90]

# }

# print(student["name"])
# print(student["grades"][1])
# student["age"] = 22
# student["Year_level"] = 3
# print(student["Year_level"])

# for key, value in student.items():
#     print(key, ":", value)


# def calculate_average(numbers):
#     total = sum(numbers)
#     count = len(numbers)
#     return total / count
# result = calculate_average([80,90,100])
# print(result)


# def classify_bmi(bmi):
#     if bmi < 18.5:
#         return "UnderWeight"
#     elif bmi < 25:
#         return "Normal"
#     elif bmi < 30:
#         return "Overweight"
#     else:
#         return "Obese"
    
# print(classify_bmi(24))

# def greet(name="Student"):
#     print("hello", name)

# greet()
# greet("Charlie")



# def health_check(temperature, has_cough):
#     if temperature > 38 and has_cough:
#         return "you have flue"
#     elif temperature > 38:
#         return "Fever"
#     elif has_cough:
#         return "Mild cough"
#     else:
#         return "No symtoms"
    
# print(health_check(39, True))

# def assistant(user_inputs):
#     user_inputs = user_inputs.lower()

#     if "hello" in user_inputs:
#         return "hi dear"
#     elif "weather" in user_inputs:
#         return "its raining"
#     elif "Time" in user_inputs:
#         return "9:35"
#     elif "bye" in user_inputs:
#         return "byebye!"
#     else:
#         return "sorry you dont have a answer"

# while True:
#     text = input("you:")
#     if text.lower() == "quit":
#         break
#     print("assistant", assistant(text))


# def check_adoption_ready(species, age_month, vaccinated):
#     if species not in ["dog", "cat"]:
#         return "unsupported" 
#     elif not vaccinated:
#         return "not ready"
#     elif age_month >= 2:
#         return "Ready for adoption"
#     else:
#         return "not ready"
    
# dog_list = []
# cat_list = []
# waiting_for_vaccinantion = 0

# while True:
#     species_input = input("Enter animal species (dog/cat, or 'done' to stop):").strip().lower()

#     if species_input == "done":
#         break
    
#     name = input("enter animals name").strip()
#     age_input = int(input("enter age in months"))
#     vaccinated_input = input("is this animal vaccinated? yes/no: ").strip()


#     is_vaccinated = vaccinated_input == "yes"

#     result = check_adoption_ready(species_input, age_input, is_vaccinated)

#     if result == "Ready for adoption":
#         if species_input == "dog":
#             dog_list.append(name)
#         elif species_input == "cat":
#             cat_list.append(name)
#         print(name + ": ready for adoption")
#     elif result == "not ready: needs vaccination":
#         waiting_for_vaccinantion +=1
#         print(name + ":not ready, needs vacciantion" )
#     else:
#         print(name + "+ unsupported species, not added list")

#     print()

#     print("Dog list", dog_list)
#     print("cat lists", cat_list)
#     print("animals waitin for vaccinantion", waiting_for_vaccinantion)


def check_borrowing(overdue_books, status):
    if overdue_books:
        return "not allowed: overdue books"
    elif status == "suspended":
        return "not allowed: suspended account"
    elif status == "active":
        return "borrowing allowed"
    else:
        return "unsupported status"


allowed_students = []
overdue_count = 0
suspended_count = 0
successful_students = 0

while True:
    name = input("Enter student name (or 'exit' to stop):").strip()

    if name.lower() == "exit":
        break

    overdue_input = input("do you have overdue books? yes/no: ").strip().lower()
    status_input = input("enter borrower status (active/suspended): ").strip().lower()

    has_overdue = overdue_input == "yes"

    result = check_borrowing(has_overdue, status_input)

    if result == "borrowing allowed":
        num_books = int(input("how many books do you want to borrow? "))

        if num_books <= 0:
            print(name + ": no books requested, nothing borrowed")
        else:
            if num_books > 3:
                print(name + ": you asked for too many, only 3 allowed")
                num_books = 3

            allowed_students.append(name)
            successful_students += 1
            print(name + ": borrowing allowed for " + str(num_books) + " book(s)")

    elif result == "not allowed: overdue books":
        overdue_count += 1
        print(name + ": not allowed, has overdue books")

    elif result == "not allowed: suspended account":
        suspended_count += 1
        print(name + ": not allowed, account suspended")

    else:
        print(name + ": unsupported status, not added")

    print()
    print("students allowed to borrow:", allowed_students)
    print("students blocked for overdue books:", overdue_count)
    print("students blocked for suspension:", suspended_count)
    print()

print("kiosk session ended")
print("total students who successfully borrowed books:", successful_students)
