# LESSON 4C: METHOD OVERRIDING

# Parent Class
# This class contains common attributes
# and methods that can be shared by
# other classes.

class Person:

    # Constructor of the Person class

    def __init__(self, name):

        self.name = name

    # Method to display information

    def display_info(self):

        print(f"Name: {self.name}")


# Child Class
# Farmer inherits from Person

class Farmer(Person):

    # Constructor of the Farmer class

    def __init__(self, name, litres):

        # super() calls the constructor
        # of the parent class (Person).
        #
        # This creates:
        # self.name = name
        #
        # without rewriting the code.

        super().__init__(name)

        # Attribute specific to Farmer

        self.litres = litres

    # Method Overriding
    #
    # The Farmer class replaces the
    # display_info() method inherited
    # from Person with its own version.

    def display_info(self):

        print(f"Farmer Name: {self.name}")
        print(f"Milk Delivered: {self.litres} Litres")


# Creating an Object

farmer1 = Farmer("John", 50)

# Calling the Overridden Method

farmer1.display_info()