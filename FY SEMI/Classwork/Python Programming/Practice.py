# class student:
#     def __init__(self,sname,marks):
#         self.sname=sname
#         self.marks=marks

#     def calculate_percentage(self):
#         total = sum(self.marks)
#         percentage = total/3
#         return percentage

#     def display(self):
#         print("Name:",self.sname)
#         print("Percentage:",self.calculate_percentage())

# s1=student("Pranav",[80,70,90])
# s1.display()

class Employee:
    def __init__(self,ename,basic_salary):
        self.ename=ename
        self.basic_salary=basic_salary

    def calculate_bonus(self):
        bonus = (self.basic_salary * 10) / 100
        return bonus

    def display(self):
        print("Name:",self.ename)
        print("Basic Salary",self.basic_salary)
        print("Bonus:",self.calculate_bonus())

e1=Employee("Pranav",30000)
e1.display()