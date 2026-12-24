import json

# student = {
#     "name" : "Ghous Bux",
#     "age" : 20,
#     "gpa" : 3.75,
#     "city" : "Nawabshah"
# }

# # re = student
# # print(re)
# # print(type(re))

# result = json.dumps(student)
# print(result)
# print(type(result))


student = {
    "name" : "Ghous Bux",
    "age" : 20,
    "gpa" : 3.44,
    "city" : "Nawabshah",
    "Subjects" : ["SDA","DWH","HCI","LAAG"]
}

with open("student.json","w") as file:
    json.dump(student,file,indent=4)

with open("student.json","r") as file:
    data = json.load(file) # load(file) will read the ientire file and assign the text to data variable

print(data)