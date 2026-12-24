
import json
while True:

    print("1) Add Student")
    print("2) remove Student")
    print("3) view Student")
    print("4) Exit..")

    choice = int(input("what you want? : "))

    if choice == 1:
        student_data = {
            "No" : int(input("Enter student number : ")),
            "Name" : input("Enter student name : "),
            "Contact" : input("Enter student/parent contact : "),
            "Room No" : int(input("Enter Romm number : ")),
            "Fee" : int(input("What  is monthly fee : "))
        }

        with open("mini_projects/student.txt","a") as file:
            file.write(json.dumps(student_data)+"\n")
    else:
        break

    