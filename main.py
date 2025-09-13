import matplotlib.pyplot as plt
import numpy as np

students = ["Rahul", "Karan", "Wasim", "Ramesh", "Ajay", "Sartaj", "Priya"]
students_marks = [35,50,20,45,25,40,25,40]

marks_perc = []

for marks in students_marks:
    res = (marks/50)*100
    marks_perc.append(res)

print(marks_perc)

def mark_line_chart():
    plt.plot(students, students_marks)
    plt.xlabel("Students")
    plt.ylabel("Marks")
    plt.title("Student Marks Line Chart")
    plt.show()
mark_line_chart()
def mark_bar_chart():
    plt.bar(students, students_marks, color='orange')
    plt.xlabel("Students")
    plt.ylabel("Marks")
    plt.title("Student Marks Bar Chart")
    plt.show()
mark_bar_chart()
