# Slicing :-> means extracting a small portion of the string

# name = "Pyhton"

# # name[start:end:step] # here end is excluded
# print(name[0:2])


# Reversing :-> 

# syntax : string[::-1]

# name = "Ghous"
# print(name[::-1])



# String Operator (+)

# name1 = "Hello"
# name2 = "World"
# print(name1+" "+name2)


# Repetition (*) :-> repeat the String

# name = "Pyhton "
# print(name * 3)

# in / no in

# message = "I love python"
# print("love" in message)


# strip function :-> this remove the space in the string

# name = "  I   Ghous bux   "
# print(name.strip())
# print(name.rstrip()) # remove the right spaces
# print(name.lstrip()) # remove the left spaces


sentence = "I am Software engineering Student"

words = sentence.split()

print(len(words))
