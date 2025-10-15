
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}")

class Student(Person):
    def __init__(self, name, age, roll_no, marks):
        super().__init__(name, age)   # call parent constructor
        self.roll_no = roll_no
        self.marks = marks
    
    def display_info(self):
        super().display_info()
        print(f"Roll No: {self.roll_no}, Marks: {self.marks}")
    
    def is_pass(self):
        return self.marks >= 40

class GraduateStudent(Student):
    def __init__(self, name, age, roll_no, marks, specialization):
        super().__init__(name, age, roll_no, marks)
        self.specialization = specialization
    
    def display_info(self):
        super().display_info()
        print(f"Specialization: {self.specialization}")

p1 = Person("Rahul", 35)
s1 = Student("Dev", 23, 101, 85)
g1 = GraduateStudent("Riya", 24, 202, 75, "AI & ML")

print("=== Person Info ===")
p1.display_info()

print("\n=== Student Info ===")
s1.display_info()
print("Pass Status:", "Pass ✅" if s1.is_pass() else "Fail ❌")

print("\n=== Graduate Student Info ===")
g1.display_info()
