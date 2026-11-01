'''
1 Define a class and create an object in Python

class ClassName:
    def __init__(self, attribute1, attribute2):
        self.attribute1 = attribute1
        self.attribute2 = attribute2
    
    def method_name(self, param1, param2):
        pass
        
object_name = ClassName('value1', 'value2')

# Print the attributes of object_name as a dictionary

print(object_name.__dict__)

'''

'''
2 Define a class with default attribute values and create an object

class ClassName:
    def __init__(self, attribute1 = None, attribute2 = None):
        self.attribute1 = attribute1
        self.attribute2 = attribute2
    
    def method_name(self, param1, param2):
        pass

object_name = ClassName('value1', 'value2')

print(object_name.__dict__)

'''

'''
3 Define an empty class and create an object, then add attributes dynamically

class ClassName:
    pass
    
object_name = ClassName()

object_name.attribute1 = "value1"
object_name.attribute2 = "value2"

print(object_name.__dict__)

'''


class Car1:
    pass

car1 = Car1()
car1.name = "Toyota"
car1.model = "Corolla"

print(car1.__dict__)


class Car2:
    def __init__(self, brand, name, model, price):
        self.brand = brand
        self.name = name
        self.model = model
        self.price = price

    def running(self):
        print(f"The {self.brand} {self.name} is running.")

    def total_price(self, discount = 1.0, tax = 0.08):
        return self.price * (1 - discount) * (1 + tax)

car2 = Car2("Toyota", "Corolla", "2022", 20000)
print(car2.__dict__)
car2.running()
print(car2.total_price(0.1, 0.05))