
# try:
#     a = int(input("enter first number :"))
#     b = int(input("enter second number :"))

#     print(a/b)
# except ZeroDivisionError:
#     print("can not divide by zero")

# try:
#     age = int(input("enter your age : "))
#     print(age)
# except ValueError:
#     print("please enter a valid number")

# try:
#     num = int(input("enter a number : "))

#     div = 100/num

# except ValueError:
#     print("enter a valid number")
# except ZeroDivisionError:
#     print("cannot divide by zero")
# finally:
#     print("program finished")

try:
    num = int(input("enter a number : "))

    div = 100/num

except ValueError:
    print("enter a valid number")
except ZeroDivisionError:
    print("cannot divide by zero")
finally:
    print("program finished")