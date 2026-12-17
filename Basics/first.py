# identity operator

# names = ["Wahid","Ghous","Shoaib","Ghaffar","Shahid","Qayoom"]

# print("Shoaib" in names)

# print("Wahid" not in names) 

# b = [1,2,3,4]
# a = b
# c = [1,2,3,4]

# print(b is c)
# print(a is b)
# print(b is a)
# print(c is b)

# print(c is not b)
# print(a is not b)

# p1 = ["Ghous","Wahid","hyder"]
# p2 = ["Ghous","Riaz","Arshad"]

# print(p1 is p2) # returns False

# print(p1[0] is p2[0]) # return True



# Multiple inputs at a time 

# a,b = input("enter two numbers : ").split() # here a and b are Strings

# print(a+b) # here + concatinate the Strings

# a,b,c = map(int , input("enter two numbers : ").split() ) # here map function apply int to each function
# print(a)
# print(b+c)
# print(c)



# a = 10
# b = 20
# print("before swaping : ",a,b)
# temp = b
# b = a # this is swaping 
# a = temp
# print("after swaping : ",a,b)

# x,y = 10,20
# x,y = y,x
# print(x,y).

# print("\n\t\t ***Welcome To Temperature Coverter***")
# temp_in_Celsius = int(input("\n\t\tenter temprature in C : "))
# temp_in_F = (temp_in_Celsius*9/5)+32
# print("\n\t\ttemp in f is : ",temp_in_F)

# day,month,year = map(int , input("enter your birth date : ").split())
# c_day,c_month,c_year = 16,12,2026
# print("your age is",abs(c_year-year),"years",abs(month-c_month),"months and",abs(day-c_day),"days")


# marks = [10,20,30,40,50,60]

# print(30 in marks)

# p_price = int(input("enter product price : "))
# p_quantity = int(input("enter product quantity : "))

# bill = p_price*p_quantity

# discount = bill * 0.1

# netbill = bill - discount

# print("your bill is :",netbill)

age = 10

# is_p = "positive number" if age>=0 else "negative"
# print(is_p)