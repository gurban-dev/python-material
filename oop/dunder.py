# Dunder methods and variables are predefined names that let your
# objects define exactly what happens when they are used with
# Python's built-in operations (like +, print(), ==, <, >).

# The term "dunder" is short for "double underscore".

# Dunder Methods (behaviour)

# These define how objects act with built-in operations:

# Addition
# - __add__(self, other)   -> a + b

# Printing / String Representation
# - __str__(self)  -> determines what gets shown when you print or format
# 					an object.

# "Country: {}".format(luxembourg1)

# - __repr__(self) -> __repr__ is used when Python needs a representation
#   					of the object inside another structure or when no
# 					__str__ is available.

# Comparisons
# - __eq__(self, other) -> a == b

#   This method corresponds to a specific comparison operator.


# Dunder Variables (data)

# These store or expose information about objects:

# Object identity & structure
# - __dict__  -> dictionary of an object’s attributes
# - __class__ -> the class the object belongs to

# Class / definition info
# - __name__   -> name of a class, function, or module

# Special execution context
# - __name__ == "__main__" when a file is run directly:

# if __name__ == "__main__":


class Number(object):

    def __init__(self, name, value):
        self.name = name
        self.value = value

    def __lt__(self, other):
        print(
            f"self.name: {self.name}\n"
            f"other.name: {other.name}\n"
        )

        return self.value < other.value

    def __eq__(self, other):
        return self.value == other.value

    def __str__(self):
        return str(self.value)

# Positional argument.
# Only write out the argument.
num1 = Number("num1", 5)

# Keyword argument
# Write out the parameter (value) and the argument (5).
num2 = Number(name="num2", value=5)

# Calls the __eq__() dunder method.
# print(f"num1 == num2: {num1 == num2}\n")

# The operand on the left side of the operator is assigned
# to 'self' while the operand on the right side is assigned
# to 'other'.
print(f"num1 < num2: {num1 < num2}\n")

print(f"num1: {num1}\n")
print(f"num2: {num2}")