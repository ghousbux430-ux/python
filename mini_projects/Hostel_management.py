
import json
while True:

    print("1) Add Student")
    print("2) remove Student")
    print("3) view Student")
    print("4) Exit..")

    choice = int(input("what you want? : "))


    if choice == 1:
        with open("mini_projects/student.txt","a") as file:
            ID = int(input("Enter student id : "))
            name = input("Enter student name : ")
            r_No = int(input("Enter Student Room number : "))
            contact = input("Enter student/parent contact number : ")
            fee = int(input("Enter monthly fee : "))

            data = ["ID = ",ID,"Name = ",name,"Room No ",r_No,"Contact No = ",contact,"Fee = ",fee]
            file.write(str(data))

    else:
        break

    # if choice == 1:
    #     student_data = {
    #         "ID" : int(input("Enter student number : ")),
    #         "Name" : input("Enter student name : "),
    #         "Contact" : input("Enter student/parent contact : "),
    #         "Room No" : int(input("Enter Romm number : ")),
    #         "Fee" : int(input("What  is monthly fee : "))
    #     }

    #     with open("mini_projects/student.txt","a") as file:
    #         file.write(json.dumps(student_data)+"\n")
    # elif  choice == 2:
    #     s_id = int(input("enter student id to delete : "))
    #     for student in student_data:
    #         if s_id == student_data["ID"]:
                
                
    # else:
    #     break

    