
import grade
import datetime
import threading
import time


# Custom Exception
class InvalidMarksError(Exception):
    pass


# Student Class
class Student:
    def __init__(self, roll_no, name, course):
        self.roll_no = roll_no
        self.name = name
        self.course = course
        self.__marks = 0
        self.admission_date = datetime.date.today()

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            raise InvalidMarksError("Marks must be between 0 and 100")

    def get_marks(self):
        return self.__marks

    def get_grade(self):
        return grade.get_grade(self.__marks)

    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Course:", self.course)
        print("Marks:", self.__marks)
        print("Grade:", self.get_grade())
        print("Admission Date:", self.admission_date)


# Inheritance
class ScholarStudent(Student):
    def __init__(self, roll_no, name, course, scholarship):
        super().__init__(roll_no, name, course)
        self.scholarship = scholarship

    def display(self):
        super().display()
        print("Scholarship:", self.scholarship)


# Container Class
class Classroom:
    def __init__(self, class_name):
        self.class_name = class_name
        self.students = []

    def add_student(self, student_obj):
        self.students.append(student_obj)

    def show_all(self):
        for s in self.students:
            s.display()
            print("----------------")


# Multithreading
def generate_report(classroom_obj):
    print("Generating report...")
    time.sleep(2)
    classroom_obj.show_all()
    print("Report generated!")


# Object Creation
s1 = Student(101, "Sachin", "B.Tech")
s2 = Student(102, "Sam", "B.Tech")
s3 = ScholarStudent(103, "Aarav", "MCA", 25000)


# Exception Handling
try:
    s1.set_marks(90)
    s2.set_marks(85)
    s3.set_marks(96)
except InvalidMarksError as e:
    print("Error:", e)


# Container Class
c1 = Classroom("MCA Division A")
c1.add_student(s1)
c1.add_student(s2)
c1.add_student(s3)

c1.show_all()


# Thread
t1 = threading.Thread(target=generate_report, args=(c1,))
t1.start()
t1.join()
