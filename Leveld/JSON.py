import json

student = {
    "name" : "Ghous Bux",
    "age" : 20,
    "gpa" : 3.75,
    "city" : "Nawabshah"
}

# re = student
# print(re)
# print(type(re))

result = json.dumps(student)
print(result)
print(type(result))