##1. Inheritance
from turtle import title


class Animal:
    def __init__ (self, name):
        self.name = name

    
    def eat(self):
        print("Eating...")

# Dog inherits from Animal
class Dog(Animal):
    def bark(self):
        print("Woof!")

Dog1 = Dog("Buddy")
Dog1.eat()
Dog1.bark()

##2. Composition
class Heart:
    def __init__(self):
        self.beat = "Thump"

    def pump(self):
        print("Pumping blood...")

class Human:
    def __init__(self, name):
        self.name = name
        self.heart = Heart()  

    def live(self):
        print(f"{self.name} is alive.")
        self.heart.pump()

human1 = Human("Rodion")
human1.live()

##3. Aggregration
class Flower:
    def __init__(self, species):
        self.species = species

class Garden:
    def __init__(self, flowers: list[Flower]):
        self.flowers = flowers  # Flowers are created outside and passed in

f1 = Flower("Rose")
city_garden = Garden([f1])



##4. Assoscition
class Teacher:
    def __init__(self, name):
        self.name = name

class Student:
    def __init__(self, name, advisor: Teacher):
        self.name = name
        self.advisor = advisor  

    def advisory(self):
        print(f"{self.name} is advised by {self.advisor.name}"  )

student1 = Student("Sinclair", Teacher("Ms. Faust"))
student1.advisory()

##5. Dependency
class Document:
    def __init__(self, text):
        self.text = text

class Printer:
    def __init__(self,name):
        self.name = name

    def print_doc(self, doc: Document):
        print(f"Printing: {doc.text}")

doc1 = Document("Hello, World!")
printer = Printer("Canon G1010")
printer.print_doc(doc1)

##6. Realizalition
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

rect = Rectangle(5, 10)
print(f"Area of rectangle: {rect.area()}")