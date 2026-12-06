# Name: Jhasmine M. Aquino
# Section: IV - BSIT - A
# Activity: P7: Student Management System with Classes 
# Date: December 2, 2026  

# Class for subject
class Subject: 
    def __init__(self, code, title):
        self.code = code
        self.title = title

    def display(self):
        print(f"Subject: {self.code} - {self.title}")

# Class for student
class Student:
    def __init__(self, studentID, name, course, grade):
        self.studentID = studentID
        self.name = name
        self.course = course

        # Private variable para hindi basta ma-access ang grade outside nf class
        self.__grade = 0
        self.setGrade(grade)

# Kinukuha ang current grade ng student
    def getGrade(self):
        return self.__grade

# Checks if valid ang grade before i-save
    def setGrade(self, grade):
        if isinstance(grade, (int, float)) and 0 <= grade <= 100:
            self.__grade = grade
            return True
        print(f"{grade} is an invalid grade! Grade must be a number from 0-100.")
        return False

# Displays the complete details of student
    def display(self):
        print(f"Student ID: {self.studentID} | Student Name: {self.name} | Course: {self.course} | Grade: {self.__grade}")

# Ginagamit para palitan ang selected student information
    def update(self, name=None, course=None, grade=None):
        if name is not None:
            self.name = name
        if course is not None:
            self.course = course
        if grade is not None:
            self.setGrade(grade)

# Class na nagma-manage ng section, subject, at listahan ng students
class Section:
    def __init__(self, sectionName, subject):
        self.sectionName = sectionName
        self.subject = subject  # a Subject object
        self.students = []      # holds Student objects

    def addStudent(self, student):
        self.students.append(student)

    def listStudents(self):
        print(f"\nSection: {self.sectionName}")
        self.subject.display()
        print("-" * 70)
        for student in self.students:
            student.display()

def main():
    # Creates subject and section objects
    subject = Subject("ELECTIVE 4", "Python Programming")
    section = Section("IV - BSIT - A", subject)

    # Creates student objects
    student1 = Student("23-LN-4665", "Jhasmine Aquino", "BSIT", 90)
    student2 = Student("23-LN-5053", "Angelo Dela Llarte", "BSIT", 87)
    student3 = Student("23-LN-6357", "Aristia Manuel", "BSIT", 85)

    # Adds the student sa section
    section.addStudent(student1)
    section.addStudent(student2)
    section.addStudent(student3)

    # Displays the student records before mag-update
    section.listStudents()

    # Updates the name and grade of student
    print("\n===== Updating Jhasmine Aquino =====")
    student1.update(name="Jhasmine Aquino", grade=92)
    student1.setGrade(150)

    # Displays the records after update
    print("\n===== After update =====")
    section.listStudents()


main()