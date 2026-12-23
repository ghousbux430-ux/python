import os
# file = open("Leveld/data.txt","w") # this will open the file 

# file.write("hello world, I am learning python for my machine learning\n") # this will write the text into the file
# file.write("Ali\n")
# file.write("Ahmed\n")
# file.write("Wahid\n")
# file.write("Hyder")

# file = open("Leveld/data.txt","r")

# # data = file.read() # this will read the whole file
# # print(data)
# # line1 = file.readline() # this will read a single line from the file
# # line2 = file.readline()
# # print(line1)
# # print(line2)
# data = file.readlines() # this will return all lines as a list
# print(data)


# file.close()


# file = open("Leveld/student.txt","a") # this will the text at the end (if I open this file in "w" mode the existing text will replaced)
# file.write("I am currently studying at MUET jamshoro")
# file.close()

# with open("message.txt","w") as file:
#     file.write("Welcome to python File handling")

# with open("message.txt","r") as file:
#     data = file.read()
#     print(data)

# if os.path.exists("message.txt"):
#     print("file exists")
#     os.remove("message.txt") # this will delete the file whose path is given to remove method
# else:
#     print("file does not exists")