def with_extra_item(items, extra_item):
    # 'eggs' is hardcoded in the subsequent line.
    # return items + ['eggs']

    # What does a Python function return by default if
    # you don't explicitly write a return statement?

    return items + [extra_item]

groceries = ['milk']

print(with_extra_item(groceries, 'eggs'))