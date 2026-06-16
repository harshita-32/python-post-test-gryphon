students = {"Amit","Sneha","Vikas","Pooja","Amit","sneha"}
print("set:", students)
students.add("Rahul")
students.add("Neha")
print("Updated Set:",students)
marks = {
    "Amit": 75,
    "Sneha":60,
    "Vikas": 77,
    "Pooja": 68
}
for name, mark in marks.items():
    print(name, ":", mark)
marks["Rahul"] = 80 
print("\nUpdated Dictionary:")
for name, mark in marks.items():
    print(name, ":", mark)   