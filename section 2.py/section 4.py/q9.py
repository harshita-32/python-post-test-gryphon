import json 
students = [
    {"name": "amit", "age": 21, "city": "Bhopal", "course": "CSBS", "marks": 75},
    {"name": "Sona", "age": 22, "city": "Basoda", "course": "CSE", "marks": 60},
    {"name": "Mona", "age": 45, "city": "jaipur", "course": "CSS", "marks": 20},
    {"name": "Riya", "age": 50, "city": "vidisha", "course": "AIML", "marks": 92}
]
with open("students.json","w")as file:
    json.dump(students, file, indent=4)
with open("students.json","r")as file:
    data = json.load(file)
print("students with marks > 70:")
for student in data:
    if student["marks"] > 70:
        print(student)
print("Total Students:",len(data))           


