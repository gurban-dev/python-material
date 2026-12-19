# Polymorphism allows different classes to implement methods with
# the same name but different behaviors. In inheritance, a child
# class can override a method inherited from its parent class.

# Two empty lines should be reserved above a class definition.

# Mammal is a parent class.
class Mammal(object):
	'''
	The __init__() method accepts an argument for the mammal's species.
	It is known as the constructor of a class and its purpose is to
	initialise the state of an object.'''
	def __init__(self, species):
		# Assign the parameter "species" to instance variable called
		# '__species'.
		self.__species = species

		print('self.__species:', self.__species)

	# The show_species() method displays a message indicating the mammal's
	# species.
	def show_species(self):
		print('I am a', self.__species)

	# The make_sound() method is the mammal's way of making a generic sound.
	def make_sound(self):
		print('Grrrrr\n')


# The Dog class inherits from the Mammal class.
class Dog(Mammal):
	'''
	Dog's constructor method calls its parent's __init__() method
	passing 'Dog' as the species.

	Besides the "self" parameter, the __init__() method doesn't accept
	any other parameters.'''
	def __init__(self):
		# Mammal.__init__(self, 'Dog')

		# super() references the parent class.
		# With super(), self does not have to be passed as
		# an argument to the parent class' constructor method.
		super().__init__("Dog")

	# The make_sound() method overrides the parent's make_sound() method.
	def make_sound(self):
		print('Woof! Woof!\n')


# The Cat class inherits from the Mammal class.
class Cat(Mammal):
	# Cat's constructor method calls the parent's __init__()
	# method passing 'Cat' as the species.
	def __init__(self):
		super().__init__('Cat')

	# The make_sound() method overrides the parent's make_sound() method.
	def make_sound(self):
		print('Meow\n')