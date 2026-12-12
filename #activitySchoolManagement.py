#activitySchoolManagement.py
from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def get_age(self):
        print("Age: ", self.age)

    def get_name(self):
        print("Name: ", self.name)

    @abstractmethod
    def role(self):
        pass


class Person1(Person):
    def __init__(self,name, age):
        self.name = name
        self.__age = 0
        self.set_age(age)

    def set_age(self, age):
        if age >= 0:
            self.__age = age
        else:
            print("Age cannot be negative.")

    def get_name(self):
        print("Name: ", self.name)

    def get_age(self):  
        print("Age: ", self.__age)

    def role(self):
        print(self.name, "is a person.")


person1 = Person1("Lina", 20)
person1.get_name()
person1.get_age()

#Its better to acces to easily change the age without breaking encapsulation

class Student(Person):
    def __init__(self, name, age):
        super().__init__(name, age)
    def study(self):
        print("The student studies.")
    def role(self):
        print(self.name, "is a student.")

student = Student("Lisa", 20)
student.get_name()
student.get_age()
student.study()

class Teacher(Person):
    def __init__(self,name,age):
        super().__init__(name, age)

    def teach(self):
        print(self.name, "is teaching.")

    def role(self):
        print(self.name, "is a teacher.")

teacher = Teacher("Mona", 30)
teacher.get_name()
teacher.get_age()
teacher.teach() 

class Principal(Person):
    def __init__(self,name,age):
        super().__init__(name, age)

    def manage_school(self):
        print(self.name, "is managing the school.")

    def role(self):
        print(self.name, "is the principal.")

principal = Principal("Mr. X", 55)
principal.get_name()
principal.get_age()
principal.manage_school()


class GuidanceCounselor(Person):
    def __init__(self,name,age):
        super().__init__(name, age)

    def assist_students(self):
        print(self.name, "is counseling students.")

    def role(self):
        print(self.name, "is a guidance counselor.")

counselor = GuidanceCounselor("Ms. Y", 40)
counselor.get_name()
counselor.get_age()
counselor.assist_students()

people = [student, teacher, principal, counselor]
for person in people:
    person.role()