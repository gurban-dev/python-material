'''
A decorator is a function that takes another function as input
and returns a new function with modified behavior, without
changing the original function's code.

Use case:
Logging and debugging: Inspect function calls, arguments,
and return values without modifying the original function.
'''

# Three layers are used to receive the original function,
# define a wrapper, and return the wrapper.
def decorator_func(function):
	# The parameter 'function' references the original function
	# that was passed to decorator_func() as an argument.

	# *args collects positional arguments into a tuple.
	# **kwargs collects keyword arguments into a dictionary.
	def wrapper(*args, **kwargs):
		print(f"Function name: {function.__name__}")

		if args:
			print("Positional arguments:", args)

		if kwargs:
			print("Keyword arguments:", kwargs)

		return_val = function(*args, **kwargs)

		print('return_val:', return_val)

		print(f'\nThe invocation of {function.__name__} finished.\n')

		return return_val

	# return wrapper returns the wrapper function itself.
	# It does not execute wrapper().

	# This allows Python to replace the original function
	# with wrapper while keeping the same function name.

	# The wrapper executes when say_hello() is subsequently called.

	# Remember that functions are first-class objects, so
	# they can be assigned to variables.

	# The original function is still accessible through the
	# 'function' variable inside wrapper().

	# The original function name now refers to the wrapper
	# function when called outside the decorator.
	return wrapper

# say_hello() is being decorated with @decorator_func.

# The decorator_func() function is accepting say_hello as a
# parameter.
@decorator_func
def say_hello():
	print('Hello!')

# The following has the same effect as the decorator on line 53:
# say_hello = decorator_func(say_hello)

print('say_hello():')
say_hello()

@decorator_func
def add(num1, num2):
	print(f'num1: {num1}, num2: {num2}')

	return num1 + num2

# The same as:
# add = decorator_func(add)

print('add(5, num2=6):')
total = add(5, num2=6)

# print('total:', total)