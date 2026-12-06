# Name: Jhasmine M. Aquino
# Section: IV - BSIT - A
# Activity: P5: Student Information File System
# Date: November 29, 2026  

# File kung saan mase-save ang mga student records
file_path = "students.txt" 

students = [] 

# Reads the existing records in the file when the program starts
def studentRecords():  
    try:
        with open(file_path, "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                parts = line.split("|")
                if len(parts) == 4:
                    students.append(parts)
        print("Loaded", len(students), "record(s) from", file_path)

    # If wala pang existing file, magstart ang program sa empty list
    except FileNotFoundError:
        print(f"{file_path} not found. Starting with an empty list.")
    except Exception as e:
        print("Something went wrong while reading the file: ", e)

# Saves the student records sa student.txt
def saveStudents():  
    try:
        with open(file_path, "w") as file:
            for student in students:
                file.write(student[0] + "|" + student[1] + "|" + student[2] + "|" + student[3] + "\n")
    except Exception as e:
        print("Could not save the file: ", e)

# Hinahanap kung may student na kapareho ng ID na inilagay
def lookForStudent(studentID): 
    for student in students:
        if student[0] == studentID:
            return student
    return None

# Gets the general average at chine-check kung valid ang input
def getAverage():
    while True: 
        try:
            average = float(input("General Average: "))
            if average < 0 or average > 100:
                print("Average must be from 0 to 100. Please try again.")
            else:
                return str(average)
        except ValueError:
            print("Invalid input. Please type a number.")

# Adds new student record kung valid ang mga inilagay na details
def addStudent():
    print("\n===== ADD STUDENT =====")
    studentID = input("Enter Student ID: ").strip()

    if studentID == "":
        print("ID cannot be empty.")
        return

    # Checks if may existing student na with the same ID
    if lookForStudent(studentID) is not None:
        print(f"{studentID} already exists.")
        return

    name = input("Enter Full Name: ").strip()
    course = input("Enter Course/Section: ").strip()

    if name == "" or course == "":
        print("Name and course/section cannot be empty.")
        return

    average = getAverage()

 # Pinagcocombine ang details ng student bilang isang record
    newStudent = [studentID, name, course, average]

    try:
        with open(file_path, "a") as file:
            file.write(studentID + "|" + name + "|" + course + "|" + average + "\n")
        
        students.append(newStudent)
        print("=============================================")
        print(f"Student {name} is successfully added and saved.")
    except Exception as e:
        print("Could not save the student: ", e)

# Displays all student records
def displayStudents():
    print("\n===== ALL STUDENTS =====")
    if len(students) == 0:
        print("No student records yet.")
        return

    print("\nID".ljust(12), "Name".ljust(25), "Course/Section".ljust(15), "Average")
    print("-" * 65)
    for student in students:
        print(student[0].ljust(12), student[1].ljust(25), student[2].ljust(15), student[3])
        print("-" * 65)

# Searches and displays student details using the student ID
def searchStudent():
    print("\n===== SEARCH STUDENT =====")
    studentID = input("Enter Student ID: ").strip()
    student = lookForStudent(studentID)

    if student is None:
        print("Student not found.")
    else:
        print("=============================================")
        print("ID: ", student[0])
        print("Name: ", student[1])
        print("Course/Section: ", student[2])
        print("General Average: ", student[3])

# Ina-update ang details ng student na napili gamit ang ID
def updateStudent():
    print("\n===== UPDATE STUDENT =====")
    studentID = input("Enter the ID of the student to update: ").strip()
    student = lookForStudent(studentID)

    if student is None:
        print("Student not found.")
        return

    print("Current student details: ", student[1], "|", student[2], "|", student[3])
    print("(Press enter to keep the current value)")

# Puwedeng palitan ang details o i-enter lang para hindi na mabago ang dating value
    newName = input("Enter Full Name: ").strip()
    newCourse = input("New Course/Section: ").strip()
    newAverage = input("New General Average: ").strip()

    if newName != "":
        student[1] = newName
    if newCourse != "":
        student[2] = newCourse
    if newAverage != "":
        try:
            average = float(newAverage)
            if average < 0 or average > 100:
                print("Average must be from 0 to 100. Average not changed.")
            else:
                student[3] = str(average)
        except ValueError:
            print("Invalid average. Average not changed.")
# Saves the updated details
    saveStudents()
    print("Update saved!")


def main():
    studentRecords()

    while True:
        print("\n===== STUDENT INFORMATION FILE SYSTEM =====")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student by ID")
        print("4. Update Student")
        print("5. Exit")
        print("=============================================")

        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            addStudent()
        elif choice == "2":
            displayStudents()
        elif choice == "3":
            searchStudent()
        elif choice == "4":
            updateStudent()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please type a number from 1 to 5.")


main()




    

