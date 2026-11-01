'''
Attributes in Python are used to store information about an object. They can be instance attributes, class attributes, or dynamic attributes.
    Instance attributes are defined within the __init__ method and are unique to each instance.
    Class attributes are shared among all instances of the class.

    Dynamic attributes can be added to an instance at runtime.
'''
class Car:
    # Class attributes
    wheels = 4
    tax_rate = 0.1

    def __init__(self, brand, name, color, price):
        # Instance attributes
        self.brand = brand
        self.name = name
        self.color = color
        self.price = price

    def __str__(self):
        return f"{self.brand} {self.name} ({self.color}) - ${self.price}"
    
    def runn(self):
        return f"{self.brand} {self.name} is running."

    def total_price(self):
        return self.price * (1 + self.tax_rate)

car1 = Car("Toyota", "Corolla", "Red", 20000)
print(car1)
print(car1.total_price())

car2 = Car("Honda", "Civic", "Blue", 22000)
print(car2)
print(car2.total_price())
