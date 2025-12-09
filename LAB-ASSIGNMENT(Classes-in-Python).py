#!/usr/bin/env python
# coding: utf-8

#  # NAME:IQRA LIAQAT
#  # (FA25-BBD-154)

#  ## TASK:1

# In[1]:


class person:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city =city
p = person("iqra", 20, "Lahore")
print(p.name, p.age, p.city)


#  ## TASK:2

# In[2]:


class car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
Car = car("Toyota", "corolla", 2025)
print(Car.make, Car.model, Car.year)


#  ## TASK:3

# In[13]:


import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * (self.radius ** 2)

    def circumference(self):
        return 2 * math.pi * self.radius
circle = Circle(5)
print(f"Area of the circle: {circle.area():.2f}")
print(f"Circumference of the circle: {circle.circumference():.2f}")


#  ## TASK:4

# In[14]:


class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)
rectangle = Rectangle(10, 5)
print(f"Area of the rectangle: {rectangle.area()}")
print(f"Perimeter of the rectangle: {rectangle.perimeter()}")


#  ## TASK:6

# In[15]:


class Book:
    def __init__(self, title, author, publication_year):
        # Initialize the attributes of the book
        self.title = title
        self.author = author
        self.publication_year = publication_year
    def __str__(self):
        return f"'{self.title}' by {self.author} ({self.publication_year})"
book = Book("To Kill a Mockingbird", "Harper Lee", 1960)
print(book)  


#  ## TASK:9

# In[16]:


class Shape:
    def area(self):
        raise NotImplementedError("Subclasses must implement the area method")
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        import math
        return math.pi * (self.radius ** 2)
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def area(self):
        return self.length * self.width
class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height
    def area(self):
        return (self.base * self.height) / 2
circle = Circle(5)
print(f"Circle area: {circle.area():.2f}")
rectangle = Rectangle(10, 5)
print(f"Rectangle area: {rectangle.area()}")
triangle = Triangle(6, 4)
print(f"Triangle area: {triangle.area()}")


#  ## TASK:10

# In[17]:


class Animal:
    def __init__(self, name, sound):
        self.name = name
        self.sound = sound

    def make_sound(self):
        print(f"{self.name} says: {self.sound}")

class Dog(Animal):
    def __init__(self, name):
        super().__init__(name, "Woof")

# Subclass Cat
class Cat(Animal):
    def __init__(self, name):
        super().__init__(name, "Meow")

class Cow(Animal):
    def __init__(self, name):
        super().__init__(name, "Moo")
        
dog = Dog("Buddy")
dog.make_sound() 

cat = Cat("Whiskers")
cat.make_sound() 

cow = Cow("Daisy")
cow.make_sound()  


# In[ ]:




