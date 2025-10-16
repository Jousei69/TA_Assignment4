class Person:
    def __init__(self, name):
        self.name = name

    def show_info(self):
        print(f"Name: {self.name}")

class Student(Person):
    def __init__(self, name, student_id):
        super().__init__(name)
        self.student_id = student_id

    def show_info(self):
        print(f"Student Name: {self.name}, ID: {self.student_id}")

class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def show_info(self):
        print(f"Teacher Name: {self.name}, Subject: {self.subject}")

class School:
    def __init__(self):
        self.members = []

    def add_member(self, person):
        self.members.append(person)

    def show_members(self):
        print("\n--- School Members ---")
        for member in self.members:
            member.show_info()

student1 = Student("Alice", "S001")
student2 = Student("Bob", "S002")
teacher1 = Teacher("Mr. Smith", "Math")

school = School()
school.add_member(student1)
school.add_member(student2)
school.add_member(teacher1)

school.show_members()
