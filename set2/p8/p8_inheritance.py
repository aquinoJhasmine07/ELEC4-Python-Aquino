# Name: Jhasmine M. Aquino
# Section: IV - BSIT - A
# Activity: P8: Inheritance and Polymorphism  
# Date: December 2, 2026 

# Parent class na naglalaman ng common information ng isang person
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"\nHi, My name is {self.name} and I'm {self.age} years old.")

# Student class na nagmamana ng attributes at methods mula sa Person
class Student(Person):
    def __init__(self, name, age, hobby):
        # Kinukuha ang name at age mula sa constructor ng parent class
        super().__init__(name, age)
        self.hobby = hobby

    def introduce(self):
        print(f"Hi, My name is {self.name} and I'm {self.age} years old. My hobby is {self.hobby}.")

# Teacher class na nagmamana rin ng properties mula sa Person
class Teacher(Person):
    def __init__(self, name, age, school):
        # Ginagamit ang constructor ng Person para sa name at age
        super().__init__(name, age)
        self.school = school

    def introduce(self):
        print(f"Hi, I am {self.name} and I'm {self.age} years old. I teach at {self.school}.\n")

# Main function kung saan ginagawa ang objects at ipinapakita ang introductions
def main():
    people = [
        Person("Julia Sendaydiego", 22),
        Student("Jhasmine Aquino", 22, "reading manhwas"),
        Teacher("Severus Snape", 31, "Hogwarts School of Witchcraft and Wizardry")
    ]
  # Tinatawag ang sariling introduce() method ng bawat object
    for person in people:
        person.introduce()

main()


# This program shows inheritance by allowing the Student and Teacher classes to inherit the name and age attributes from the Person class using super().
# May sarili ring additional attributes ang bawat child class, tulad ng hobby para sa Student at school para sa Teacher.
# Ipinapakita naman ang polymorphism by using the same introduce() method sa tatlong classes pero magkakaiba ang kanilang outputs.
# Tinatawag ng for loop ang introduce() method ng bawat object, at nag-iiba ang output depende sa class nito.