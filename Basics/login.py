
# passward = input("enter your passward : ")

print("\t\t\t\t***LOGIN SYSTEM***")
print("\t\t\t\t  1: Sign Up")
print("\t\t\t\t  2: Login")
print("\t\t\t\t  3: My profile")

choice = int(input("\t\t\t\t  What you want.? : "))
f_name = ""
l_name = ""
gmail = ""
passward = ""

is_want = "yes"

while is_want == "yes":

    if(choice == 1):
        f_name = input("\t\t\t\t  first name : ")
        l_name = input("\t\t\t\t  second name : ")
        gmail = input("\t\t\t\t  gmail : ")
        passward = input("\t\t\t\t  enter passward : ")

    is_want = input("do you want to continue (yes)/(no): ")
    
