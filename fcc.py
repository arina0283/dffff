class Student:
    def __init__(self, name, age, average_grade):
        self.name = name
        self.age = age
        self.average_grade = average_grade

    def info(self):
        print(f"Имя: {self.name}, Возраст: {self.age}, Средний балл: {self.average_grade}")


class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Недостаточно средств!")

    def check_balance(self):
        return self.balance



class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def is_long(self):
        return self.pages > 300


class Car:
    def __init__(self, brand, speed=0):
        self.brand = brand
        self.speed = speed

    def accelerate(self, value):
        self.speed += value

    def brake(self, value):
        self.speed = max(0, self.speed - value)



class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print("Гав!")

    def human_age(self):
        return self.age * 7



class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_price(self):
        return self.price * self.quantity

    def apply_discount(self, percent):
        self.price *= (1 - percent / 100)



class Teacher:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject

    def teach(self, student):
        print(f"Учитель {self.name} учит ученика {student.name}")


class Student2:
    def __init__(self, name, class_name):
        self.name = name
        self.class_name = class_name



class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

    def circumference(self):
        return 2 * 3.14 * self.radius



class TodoList:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def remove_task(self, task):
        if task in self.tasks:
            self.tasks.remove(task)
        else:
            print("Задача не найдена")

    def show_tasks(self):
        for task in self.tasks:
            print(task)



        s = Student("Sara", 17, 4.7)
        s.info()

r = Rectangle(8, 4)
print(r.area())
print(r.perimeter())

acc = BankAccount("Maria", 400)
acc.deposit(75)
acc.withdraw(50)
print(acc.check_balance())

b = Book("Dead zone", "Stephen King", 260)
print(b.is_long())

car = Car("audi")
car.accelerate(80)
car.brake(30)
print(car.speed)

dog = Dog("Rex", 4)
dog.bark()
print(dog.human_age())

p = Product("headphones", 15000, 3)
print(p.total_price())
p.apply_discount(15)
print(p.price)

t = Teacher("Daria", "English")
st = Student2("Sergey", "11d")
t.teach(st)

c = Circle(7)
print(c.area())
print(c.circumference())

todo = TodoList()
todo.add_task("Сделать проект")
todo.add_task("Позвонить другу")
todo.show_tasks()
todo.remove_task("Сделать проект")
todo.show_tasks()