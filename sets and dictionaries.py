student = { 
    "name": "Manya",
    "USN" :  "1VW25CS061",
    "Department":"CSE",
    "Score":"90"}
print(student)
print(student.keys())
print(student.values())
print(student.items())
print(student.get("name"))
print(student.pop("Score"))
print(student.update({"Age": 19}))
print(student.pop("Department"))
print(student.items())
print(student.update({"year": 2024}))
print(student.update({"name": "Manya M"}))

numbers = [11,102, 23, 44, 55, 66, 77, 88, 99]

multiples_of_3 = [n for n in numbers if n % 3 == 0]

print(multiples_of_3)