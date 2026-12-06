# class Account:
#     def __init__(self,bal, acc):
#         self.bal = bal
#         self.acc = acc

#     def debit(self, amount):
#         self.bal -= amount
#         print(amount, "was debited")

#     def credit(self, amount):
#         self.bal += amount
#         print(amount, "was credited")

#     def get_bal(self):
#         return self.bal


# acc1 = Account(10000, 12345)
# print(acc1.bal, acc1.acc)
# acc1.credit(2000)
# print(acc1.get_bal())

# 

class Student:
    marks = [85, 90, 78, 92, 88]

    def avg(self):
        sum = 0
        for i in self.marks:
            sum += i
        self.average = sum / 5
        print("Average of marks is: ",self.average)

    def get_grade(self):
        if self.average >= 90:
            print("Grade A")
        elif self.average >= 75:
            print("Grade B")
        elif self.average >= 60:
            print("Grade C")
        elif self.average >= 40:
             print("Grade D")
        else:
            print("Grade F")
        

    def __init__(self, name, roll_no, dep):
        self.name = name
        self.roll_no = roll_no
        self.dep = dep
        print(name , roll_no , dep)

s1 = Student("Saloni", 43, "AIML")
s2 = Student("Anuja", 50, "Computer")
s1.avg()
s1.get_grade()
