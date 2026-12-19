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


# sentence = "I am Software engineering Student"

# words = sentence.split()

# print(len(words))

# text = input("enter a character : ")

# vovels = "aeiou"
# count = 0

# for character in text.lower():
#     if character in vovels:
#         count+=1

# print("the text having",count,"vovels")

# passward generator

# passward = input("enter your passward : ")

# has_digit = False
# has_upper = False

# for character in passward:
#     if character.isdigit():
#         has_digit = True

#     if character.isupper():
#         has_upper = True


# if len(passward) >=8 and has_digit and has_upper:
#     print("passward is valid")
# else:
#     print("passward is invalid")

