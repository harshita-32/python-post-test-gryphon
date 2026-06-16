class Person:
    def walk(Self):
        print("Person is walking")
class Teacher(Person):
    def teach(self):
        print("Teacher is teaching")
class student(Person):
    def study(self):
        print("Student is studying")
t = Teacher()
s = student()
t.walk()
t.teach()
s.walk()
s.study()                        
