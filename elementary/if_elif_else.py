temp = 2

# Once one of the conditions is True, the program moves past
# the if-elif-else statement.

# If the program already determined that the temperature is
# less than zero, does it still have to check if it is less
# than 10?

if temp < 0:
    print('Wear your thickest winter coat!')

elif temp < 10:
    print('Wear your winter jacket!')

else:
    print('Wear your light jacket!')

# Unlike the above, use two separate if statements when
# the conditions are not related to each other.

morning = True
snowing = True

# Why is it wrong to use an if-elif statement for checking
# whether it's morning and snowing?
if morning:
    print("Make coffee.")
elif snowing:
    print("Wear snow shoes.")