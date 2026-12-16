
import numpy as np

# Calculate average marks
mark = np.array([78, 85, 53, 95])
average = mark.mean()
print("Average:", average)

# Create a two-dimensional array
marks = np.array([
    [78, 85, 53, 95],
    [89, 45, 96, 79],
    [63, 65, 68, 69],
    [56, 58, 71, 63],
    [86, 69, 76, 89]
])

print("Student marks:")
print(marks)

# Create student names
students = np.array(["Sneha", "Harshit", "Reva", "Ketan", "Swara"])
print("Students:", students)

# Calculate student-wise average
stud_avg = marks.mean(axis=1)
print("Student-wise average:", stud_avg)

# Students requiring academic support
at_risk = students[stud_avg < 65]
print("Students requiring support:", at_risk)

# Number of failed subjects for each student
failed = (marks < 40).sum(axis=1)
print("Failed subjects:", failed)

# Highest marks in each subject
highest = marks.max(axis=0)
print("Highest marks in each subject:", highest)

# Highest marks for each student
high = marks.max(axis=1)
print("Highest marks by each student:", high)

# Students scoring above 75% average
top_stud = students[stud_avg > 75]
print("Students above 75% average:", top_stud)

# Lowest marks in each subject
low = marks.min(axis=0)
print("Lowest marks in each subject:", low)

# Count students who failed in each subject
failed_count = (marks < 40).sum(axis=0)
print("Failed students in each subject:", failed_count)

# Add 5 grace marks without exceeding 100
updated_marks = np.clip(marks + 5, 0, 100)
print("Original marks:")
print(marks)

print("Updated marks:")
print(updated_marks)
