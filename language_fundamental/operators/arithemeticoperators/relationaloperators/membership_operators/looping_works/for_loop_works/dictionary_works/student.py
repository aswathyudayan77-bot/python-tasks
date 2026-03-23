
"""
create a dictionary to store a student detail's
id,name,course,marks,tasks
"""

student={"id":1234,"name":"vishnu","course":"python","marks":100,}

print(student["name"])

# uodate marks by adding 5 bonus marks
student["marks"]+=5

print(student)

student["grade"]="A+"

if "attendance" in student:

    print("yes")

else:

    print("no")

print(student)