
# info = {
#     "name" : "Ghous Bux",
#     "age" : 20,
#     "gpa" : 3.75,
#     "department" : "Software engineering"
# }

# # print(info)
# # print(type(info))
# print(info["name"])

# info["city"] = "Nawabshah"
# print(info)


student = {
    "name": "Ghous",
    "age": 19,
    "cgpa": 3.75
}

# removed = student.pop("age")

# print(removed)
# print(student)

# for value in student.values(): # it returns only the values
#     print(value)


# for key in student:
#     print(key)

# for both 

for key, value in student.items(): # items() function return both key and value pairs
    print(key,":",value)
