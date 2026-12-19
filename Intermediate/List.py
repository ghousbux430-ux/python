
# numbers = [1,2,3,4,5,6,7,8,9]
# print(numbers[::-1])

# append Function :-> to add a value at the end
# fruits = ["mango","orange","banana"]
# print(fruits)
# fruits.append("apple")
# print(fruits)
# fruits.insert(1,"peer")
# print(fruits)

# marks = [60,70,80,90]
# gpa = [3.44,3.75,3.28]

# marks.extend(gpa)
# print(marks)

cart = []

while True:
    print("1) add product")
    print("2) view cart")
    print("3) remove product")
    print("4) Exit")

    choice = input("enter your choice : ")
    if choice == '1':
        name = input("enter product name : ")
        cart.append(name)
        print("product added")
    elif choice == '2':
        print("your cart\n",cart)
    elif choice == '3':
        name = input("enter product name to remove : ")
        cart.remove(name)
        print("product removed")
    elif choice == '4':
        print("Thank you")
        break
    else:
        print("invalid choice")