def check_fast_lane(minutes_left, items, teacher_pass):
        if teacher_pass:
            return "fast lane allowed"
        elif minutes_left <10 and items <= 3:
            return "fast lane approved"
        else:
            return "use regular line"
        
students_in_line = [
    {"name": "Marco", "minutes_left": 8, "items": 2, "teacher_pass": False},
    {"name": "Diane", "minutes_left": 15, "items": 1, "teacher_pass": False},
    {"name": "Kyle", "minutes_left": 5, "items": 6, "teacher_pass": False},
    {"name": "Ella", "minutes_left": 20, "items": 5, "teacher_pass": True},
]

fastlane_count = 0

for student in students_in_line:
      result = check_fast_lane(student["minutes_left"], student["items"], student["teacher_pass"])

      if result == "fast lane approved":
            fastlane_count += 1
            print(student["name"] + ":" + result)
else:
        print(student["name"] + ":" + result + " (you have" + str(student["minutes_left"]) + "minutes left, use the regular line)")
        
        print()
        print("total students approved for fast lane:", fastlane_count) 


    ##### ANSWER TO THE QUESTIONS  ###
    # Why override conditions matter:
    #      these kind of systems neeeds to be checked first since normal conditions can block a special condition before its considered
    # so if aliah checked time and the items before the teacher, her 20 min and 5 items will be rejected. so what happens here is her pass would never been
    # looked at. order matters

    # Conflicting overrides:
        #  in my conditions in the start of the code you can see the conditions. as you can see i rank them by priority 
        # and check the higher one first.


        
        