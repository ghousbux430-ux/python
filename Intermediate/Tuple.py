
numbers = (100,150,200,250)
print(numbers)

# to modify the tuple first we convert the tuple into a list then we perform list operations
num = list(numbers)
num.insert(0,50)
numbers = tuple(num)

print(numbers)