class Student:

    def __init__(self, name, roll_no, dept, marks):
        self.name = name
        self.roll_no = roll_no
        self.dept = dept
        self.marks = marks

    def avg(self):
        sum = 0
        for i in self.marks:
            sum += i
        return sum/5

    def get_grade(self):
        average = self.avg()
        if average >= 90:
            return "A"
        elif average >= 75:
            return "B"
        elif average >= 60:
            return "C"
        elif average >= 40:
            return "D"
        else:
            return "F"

s1 = Student("Saloni", 43, "AIML", [98, 99, 95, 96, 94])
print("\n----- STUDENT DETAILS -----")
print(f"Name: {s1.name}")
print(f"Roll No: {s1.roll_no}")
print(f"Department: {s1.dept}")
print(f"Marks: {s1.marks}")
print(f"Average score: {s1.avg()}")
print(f"Grade: {s1.get_grade()}")