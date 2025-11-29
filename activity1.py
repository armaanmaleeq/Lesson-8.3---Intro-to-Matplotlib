import matplotlib.pyplot as plt

students_names = ['Iman','Arzish','Abid','Arman','Imroz','Ahon','Rahib','Tazbiq']
students_marks = [32, 28, 46, 50, 43, 47, 39, 37]

marks_perc = []
for x in students_marks:
    res = (x/50)*100
    marks_perc.append(res)

print('\n', marks_perc, '\n')

def line_chart():
    plt.plot(students_names, students_marks)
    plt.title("Student Marks Graph")
    plt.xlabel("Student Names")
    plt.ylabel("Student Marks")
    plt.show()

line_chart()

def perc_bar_graph():
    plt.bar(students_names, marks_perc)
    plt.title("Student Marks Percentage Graph")
    plt.xlabel("Student Names")
    plt.ylabel("Student Marks in Percentage")
    plt.show()

perc_bar_graph()