
# Python Inheritance Example

# Parent Class
class Animal:

    def __init__(self, name):
        self.name = name

    def eat(self):
        print(self.name, "is eating.")

    def sleep(self):
        print(self.name, "is sleeping.")


# Child Class
class Dog(Animal):

    def bark(self):
        print(self.name, "is barking!")


# Creating Object
dog1 = Dog("Tommy")

# Calling Parent Class Methods
dog1.eat()
dog1.sleep()

# Calling Child Class Method
dog1.bark()
