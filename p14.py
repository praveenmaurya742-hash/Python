#Module 20 – OOP (Object Oriented Programming)

class Student:
    pass

#🔹 4️⃣ Constructor (init)
class Student:
    def __init__(self, name):
        self.name = name

s1 = Student("Amit")
print(s1.name)

# 5 methods
class Student:
    def __init__(self, name):
        self.name =name

    def greet(self):
        print("Hello",self.name)

s1 =Student("Rahul")
s1.greet()

# inheritance
class Animal:
    def speak(self):
        print("Animal speaks")
class Dog(Animal):
    pass
d =Dog()
d.speak()

#🔹 7️⃣ Polymorphism 
class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

for animal in [Dog(), Cat()]:
    animal.sound()

# 1 student Class
class Student:
    def __init__(self,name):
        self.name = name
s = Student("Amit")
print(s.name)

# 2 calculator class
class Calc:
    def add(self,a,b):
        return a+b

c = Calc()
print(c.add(5,3))

#Q1. Create a Student class and display the student name.
# Concept : Class and Object
class Student:
    name ="Rahul"
s = Student()
print(s.name)

#Q2. Create an Employee class using a constructor.
#Concept: __init__() and self
class Emoloyee:
    def __init__(self, name,salary):
        self.name =name
        self.salary =salary
e = Emoloyee ( "Amit",25000)

print(e.name)
print(e.salary)

#Q3. Create a Calculator class to add two numbers.
#Concept: Method
class Calculator:
    def add(self, a, b):
        return a+b
c= Calculator()
print(c.add(10,20)) 

#Q4. Create a Rectangle class to calculate its area.
#Concept: Constructor and Method
class Rectangle:
    def __init__(self, lenght , width):
        self.length =lenght
        self.width = width

    def area(self):
        return self.length* self.width
r = Rectangle(10,6)
print(r.area())

#Q5. Create a BankAccount class with a deposit method.
#Concept: Object and Method

class BankAccount:
    def __init__(self):
        self.balance =10000
    def deposit(self, amount):
        self.balance += amount

b = BankAccount()
b.deposit(500)
print(b.balance)

#Q6. Create a Person class and inherit it into a Student class.
#Concept: Single Inheritance

class Person:
    def show(self):
        print("I am a person")
class Student(Person):
    def study(self):
        print("I am studying")
s= Student()
s.show()
s.study()

#Q7. Create a Car class that inherits the Vehicle class.
#Concept: Inheritance
class Vehicle:
    def start(self):
        print("Vehicle started")

class Car(Vehicle):
    pass
c = Car()
c.start()

#Q8. Create Dog and Cat classes with the same sound method.
#Concept: Polymorphism
class Dog:
    def sound(self):
        print("Bark")
class Cat:
    def sound(self):
        print("Meow")
for animal in [Dog(), Cat()]:
    animal.sound()

#Q9. Override the parent class method in a child class.
#Concept: Method Overriding
class Parent:
    def show(self):
        print("Parent method")
class Child(Parent):
    def show(self):
        print("Child method")
c = Child()
c.show()

#Q10. Create a Product class to calculate the total price.
#Concept: Constructor and Method
class Prodect:
    def __init__(self,price,quantity):
        self.price =price
        self.quantity = quantity

    def total(self):
        return self.price * self.quantity

p = Prodect(500 ,3)
print(p.total())

#Module 20 – OOP (Object Oriented Programming)
# 1 class - blueprint
class Student:
    name ="Amit"
    age = 21

# object - instance of class
class Student:
    name ="Amit"
s1 =Student()
s2 = Student()
print(s1.name)
print(s2.name)

# 3 Constructor - __init__()
class Student:
    def __init__(self,name,age):
        self.name =name
        self.age =age
s1 = Student("Amit",21)
s2 = Student("Rahul", 23)

print(s1.name,s1.age)
print(s2.name,s2.age)

#4 self - Current Object
class Employee:
    def __init__(self,name):
        self.name =name
e1 = Employee("Amit")
e2 = Employee("Rahul")
print(e1.name)
print(e2.name)

# 5 method - function inside class
class Student:
    def __init__(self, name):
        self.name = name
    def greet(self):
        print("Hrllo", self.name)
s= Student("Rahul")
s.greet()

# 2 example - calculator
class Calculator:
    def add(self, a, b):
        return a + b

    def multiply(self, a, b):
        return a * b

c = Calculator()

print(c.add(10, 20))
print(c.multiply(10, 20))

# 3 Product total Price

class Prodect:
    def __init__(self,price, quantity):
        self.price = price
        self.quantity =quantity
    def total(self):
        return self.price*self.quantity
p= Prodect(500,4)
print(p.total())     

# inhertance - code Reusability
class Employee:
    def login(self):
        print("Employee logged in")

class Developer(Employee):
    def coding(self):
        print("Writing code")

d = Developer()
d.login()
d.coding()

# types Of Inheritance
# A. Single Inheritance
class Father:
    def show(self):
        print("Father class")
class Son(Father):
    pass
s = Son()
s.show

# B. Multiple INheritance
class Father:
    def skill(self):
        print("Driving")
class Mother:
    def skill2(self):
        print("Cooking")

class Child (Father, Mother):
    pass
c =Child()
c.skill()
c.skill2()

# c Multilevel inheritance
class A:
    def show_a(self):
        print("Class A")

class B(A):
    def show_b(self):
        print("Class B")

class C(B):
    def show_c(self):
        print("Class C")

c = C()

c.show_a()
c.show_b()
c.show_c()

#  d.Hierarchical inheritance
class Animal:
    def eat(self):
        print("Eating food")

class Dog(Animal):
    pass

class Cat(Animal):
     pass

d = Dog()
c = Cat()

d.eat()
c.eat()

# E. hybrid inheritance
class A:
    def show(self):
        print("Class A")

class B(A):
    pass

class C(A):
    pass

class D(B, C):
    pass

d = D()
d.show()

# 7. Polymorphism - One Name, Multiple Forms

# 1 animal sound
class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

for animal in [Dog(), Cat()]:
    animal.sound()

# 2. Payment system
class UPI:
    def pay(self):
        print("UPI Payment")

class Cash:
    def pay(self):
        print("Cash Payment")

class Card:
    def pay(self):
        print("Card Payment")
for payment in [UPI(), Cash(), Card()]:
    payment.pay()
#Example 3 – Method Overriding
class Animal:
    def sound(self):
        print("Animal sound")

class Dog(Animal):
    def sound(self):
        print("Bark")

d = Dog()
d.sound()

#Example 4 – Built-in Polymorphism
print(len("Python"))
print(len([10, 20, 30]))
print(len({"name": "Amit", "age": 21}))

#8. Super Method – super()
class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def __init__(self, name, marks):
        super().__init__(name)
        self.marks = marks

    def show(self):
        print(self.name, self.marks)

s = Student("Amit", 85)
s.show()

#Complete Practical – Employee Management System
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def details(self):
        print("Name:", self.name)
        print("Salary:", self.salary)

    def work(self):
        print("Employee working")


class Developer(Employee):

    def work(self):
        print("Developing software")


class Manager(Employee):

    def work(self):
        print("Managing team")
d = Developer("Amit", 50000)
m = Manager("Rahul", 80000)

for employee in [d, m]:
    employee.details()
    employee.work()
    print("---------------")

