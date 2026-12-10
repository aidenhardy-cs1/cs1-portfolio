#GPACalculator.py


"""This program uses the class Course which stores the name of a course, credits,
and grade to determine a student's GPA."""



class Course:
    
    """This class will use name, credits, and grade to determine a student's GPA."""
    
    
    def __init__(self, name, credit, grade):
        self.name = name
        self.credit = credit
        self.grade = grade
    
    def __repr__(self):
        return (f"{self.name.upper()}, {self.grade.upper()}, {self.credit} credits")
    
    def getPoints(grade, credit):
        if grade == "A":
            return 4 * credit
        
        if grade == "B":
            return 3 * credit
        
        if grade == "C":
            return 2 * credit
        
        if grade == "D":
            return credit
        
        if grade == "F":
            return 0
        
        
    @property
    def credit(self):
        return self._credit
    
    @credit.setter
    def credit(self, credit):
        if credit < 0:
            raise ValueError("Credits must be positive integer")
        self._credit = credit

    @property
    def grade(self):
        return self._grade
    
    @grade.setter
    def grade(self, grade):
        if grade not in ("A", "B", "C", "D", "F"):
            raise ValueError("Grade must be A, B, C, D, or F")
        self._grade = grade



number_courses = int(input("How many courses did you take? "))
grades = []
credit_list = []
total_points = 0
total_credits = 0

if number_courses < 0:
    raise ValueError("The number of courses you took must be a positive integer.")

for i in range(number_courses):
    course_name = input(f"What is the name of course {i+1}? ")
    course_grade = input("What grade did you get? ").upper()
    course_credits = int(input(f"How many credits is course {i+1}? "))
    
    course_information = Course(course_name, course_credits, course_grade)
    print(course_information)
    print()
    grades.append(course_grade)
    credit_list.append(course_credits)
    total_credits += course_credits
    
grades.sort()
print("\nYour grades in order are:")
for x in range(number_courses):
    print(grades[x])
    total_points += Course.getPoints(grades[x], credit_list[x])

print(f"Your GPA is {total_points/total_credits:.3f}")



