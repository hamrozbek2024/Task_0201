class Car:
    def __init__(self, brand):
        self.brand = brand

class Student:
    def __init__(self, name):
        self.name = name

class Book:
    def __init__(self, title):
        self.title = title

class Phone:
    def __init__(self, model):
        self.model = model

class City:
    def __init__(self, name):
        self.name = name


car = Car("BMW")
student = Student("Ali")
book = Book("Python")
phone = Phone("iPhone")
city = City("Tashkent")

print(car.brand)
print(student.name)
print(book.title)
print(phone.model)
print(city.name)
