from analysis import *
from models import Student

import re
from database import *

# 🔹 Email validation
def valid_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

# 🔹 Setup
create_table()
insert_default_data()

# 🔹 Menu
while True:
    print("\n--- MENU ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Exit")
    print("5. Analyze Data")
    print("6. Show Graph")
    print("7. Pass/Fail Chart")

    choice = input("Enter choice: ")

    if choice == "1":
          name = input("Enter name: ")
          email = input("Enter email: ")

          if not valid_email(email):
                print("Invalid email")
                continue

          try:
                marks = int(input("Enter marks: "))
                attendance = int(input("Enter attendance: "))

          except:
                print("Invalid input")
                continue

         # 🔥 ADD THIS PART HERE
          student = Student(name, marks, attendance)
          print("Grade:", student.get_grade())
          print("Attendance:", student.attendance_status())

            # 🔹 Then save to database
          add_student(name, email, marks, attendance)

    elif choice == "2":
        view_students()

    elif choice == "3":
        try:
            student_id = int(input("Enter ID: "))
            delete_student(student_id)
        except:
            print("Invalid ID")

    elif choice == "4":
        break
    
    elif choice == "5":
        basic_analysis()
        grade_distribution()

    elif choice == "6":
        marks_graph()

    elif choice == "7":
        pass_fail_chart()
    else:
        print("Invalid choice")