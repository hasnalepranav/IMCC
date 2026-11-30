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

# class Employee:
#     def __init__(self,ename,basic_salary):
#         self.ename=ename
#         self.basic_salary=basic_salary

#     def calculate_bonus(self):
#         bonus = (self.basic_salary * 10) / 100
#         return bonus

#     def display(self):
#         print("Name:",self.ename)
#         print("Basic Salary",self.basic_salary)
#         print("Bonus:",self.calculate_bonus())

# e1=Employee("Pranav",30000)
# e1.display()


# class Vehicle:
#     def __init__(self, engine):
#         self.engine = engine

#     def display(self):
#         print("Engine Type:", self.engine)


# class Car:
#     def __init__(self, cname, engine):
#         self.cname = cname
#         self.engine = engine

#     def car_display(self):
#         print("Car Name:", self.cname)
#         self.engine.display()


# # Create Engine object
# v1 = Vehicle("Petrol")

# # Pass Engine object to Car
# c1 = Car("BMW", v1)

# # Display details
# c1.car_display()

import asyncio


async def task1():
    print("Task 1 started")
    await asyncio.sleep(2)
    print("Task 1 completed")


async def task2():
    print("Task 2 started")
    await asyncio.sleep(2)
    print("Task 2 completed")


async def main():
    await asyncio.gather(task1(), task2())


asyncio.run(main())