
numbers = (100,150,200,250)
print(numbers)

# to modify the tuple first we convert the tuple into a list then we perform list operations
num = list(numbers)
num.insert(0,50)
numbers = tuple(num)

print(numbers)



## POINT :-> Hamesha tuple main multiple elements honty hain ya first element ke just bad comma, Agar aik huwa tou wo alag variable hoga


# Tuple packing and unpacking
# Tuple packing means : Putting multiple values into one tuple.
# Tuple unpacking : Putting multiple values into one tuple.

# info = ("Ghous",3.75,20)

# name,gpa,age = info

# print(name)
# print(age)
# print(gpa)

