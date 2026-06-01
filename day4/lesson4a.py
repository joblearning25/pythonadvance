# A class is a blueprint used to create objects.

# Think of a class as a template.

class Farmer:

    # A constructor is a special method
    # that runs automatically whenever
    # an object is created.

    # The constructor is written using:

    # __init__()

    # The word 'self' refers to the
    # current object being created.

    def __init__(self):

        # Attributes are variables that belong to an object.
        # Attributes are usually created inside the constructor.

        self.name = "John"
        self.litres = 50

    
    # A method is a function inside a class.
    # Methods describe what an object can do.

    # Methods use the self parameter
    # to access object attributes.

    def display_info(self):

        print(f"Farmer Name: {self.name}")
        print(f"Milk Delivered: {self.litres} Litres")


# Once an object is created, we can
# access its attributes using dot notation.
farmer1 = Farmer()

farmer1.display_info()