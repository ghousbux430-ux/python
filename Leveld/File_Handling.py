
file = open("Leveld/data.txt","w") # this will open the file 

file.write("hello world, I am learning python for my machine learning\n") # this will write the text into the file
file.write("Ali\n")
file.write("Ahmed\n")
file.write("Wahid\n")

file = open("Leveld/data.txt","r")

data = file.read()
print(data)
file.close()