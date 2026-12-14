# num1 = 10

# if(num1>0):
#     print("number is +ve")
# else:
#     print("number is -ve")
    
num1 = int(input("enter first number : "))
num2 = int(input("enter second number : "))
num3 = int(input("enter third number : "))

if(num1>num2):
    if(num1>num3):
        print(num1,"is greatest")
    else:
        print(num3,"is greatest")
elif(num2>num3):
    print(num2,"is greatest")
else:
    print(num3,"is greatest")

