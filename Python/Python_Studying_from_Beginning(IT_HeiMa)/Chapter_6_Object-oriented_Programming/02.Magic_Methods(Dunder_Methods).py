'''
Magic methods, also known as dunder methods (short for "double underscore"), are special methods in Python that start and end with double underscores. They allow you to define the behavior of your objects for built-in operations such as addition, subtraction, string representation, and more.

Some commonly used magic methods include:
    __init__(self, ...): Constructor method called when an object is created.
    __str__(self): Defines the string representation of the object.
    __repr__(self): Defines the official string representation of the object.
    __add__(self, other): Defines the behavior of the addition operator '+'.
    __sub__(self, other): Defines the behavior of the subtraction operator '-'.
    __mul__(self, other): Defines the behavior of the multiplication operator '*'.
    __truediv__(self, other): Defines the behavior of the division operator '/'.
    __eq__(self, other): Defines the behavior of the equality operator '=='.
    __lt__(self, other): Defines the behavior of the less-than operator '<'.
    __le__(self, other): Defines the behavior of the less-than-or-equal-to operator '<='.
    __gt__(self, other): Defines the behavior of the greater-than operator '>'.
    __ge__(self, other): Defines the behavior of the greater-than-or-equal-to operator '>='.
    __getitem__(self, key): Defines the behavior of accessing an item using square brackets '[]'.
    __setitem__(self, key, value): Defines the behavior of setting an item using square brackets '[]'.
    __len__(self): Defines the behavior of the 'len()' function.
    __call__(self, ...): Defines the behavior when the object is called as a function.
    __contains__(self, item): Defines the behavior of the 'in' operator.
    __iter__(self): Defines the behavior of iteration over the object.
    __next__(self): Defines the behavior of retrieving the next item during iteration.
    __enter__(self): Defines the behavior when entering a context using the 'with' statement.
    __exit__(self, exc_type, exc_value, traceback): Defines the behavior when exiting a context using the 'with' statement.

'''
class Car:
    def __init__(self, brand, name, price):
        self.brand = brand
        self.name = name
        self.price = price
        print(f"Car created: {self.brand} {self.name} {self.price}")

    def runn(self):
        return f"{self.brand} {self.name} is running."


    def __str__(self):
        return f"{self.brand} {self.name} {self.price}"

    def __repr__(self):
        return f"Car(brand={self.brand}, name={self.name}, price={self.price})"

    def __eq__(self, other):
        return self.brand == other.brand and self.name == other.name and self.price == other.price

    def __lt__(self, other):
        return self.price < other.price

    def __le__(self, other):
        return self.price <= other.price

    def __gt__(self, other):
        return self.price > other.price

    def __ge__(self, other):
        return self.price >= other.price

c1 = Car("Toyota", "Corolla", 20000)
print(c1)
print(c1.__dict__)
c2 = Car("Honda", "Civic", 22000)
print(c2)
print(c2.__dict__)

print(c1 == c2)
print(c1 < c2)
print(c1 <= c2)
print(c1 > c2)
print(c1 >= c2)

print(repr(c1))
print(repr(c2))

