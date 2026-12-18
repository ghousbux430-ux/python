
# for i in range(5):
#     print(i)


# for i in range(11,0,-1):
#     print(i)

# name = "Wahid Bux"

# for c in name:
#     print(c)



# fruits = ["Banana","Mango","Apple","Orange","Pineapple","Strawberry"]

# for f in fruits:
#     print(f)

# for i in range(1,11,1):

#     if i==5:
#         break # this will terminate the loop
#     print(i)

# for i in range(1,6):
#     for j in range(6,11):
#         print(i,j)


#multiplication tables of the numbers from 1 to 3
# for i in range(1,4):
#     for j in range(1,11):
#         print(i,"X",j,"=",i*j)

#     print("---------------------")

# for i in range(5):
#     for j in range(5):
#         print("*",end=" ")

#     print()

# for i in range(1,6):
#     for j in range(i):
#         print("*",end=" ")

#     print()


# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j,end=" ")

#     print()

# Factorial of a number 

# number = int((input("enter number : ")))

# fact = 1

# for i in range(1,number+1):
#     fact*=i

# print("factorial of the given number is : ",fact)

# c_passward = "mari@123"
# attemps = 0

# while attemps<3:

#     passward = input("enter the passward : ")

#     if passward == c_passward:
#         print("login successful....")
#         break
#     else:
#         print("incorrect passward")
#         attemps+=1

#     if(attemps==3):
#         print("account temporary locked")
#         break


digit = int(input("enter a number : "))
count = 0

while digit >=1:
    digit /= 10
    count +=1

print(count)