from src.code import get_individual, get_tallness, get_grade

name = input("Enter your name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height: "))
gpa = float(input("Enter your GPA score: "))

individual = get_individual(age)
tallness = get_tallness(height)
grade = get_grade(gpa)

print(name + " who is " + individual + " is " + tallness + " and " + grade + " for the campus")