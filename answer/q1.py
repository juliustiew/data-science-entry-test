def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    
    # Check if both x and y are numeric (int, float, or complex) using type()
    # We create a tuple of the allowed types
    allowed_types = (int, float, complex)
    
    # We check if the type of x is in our tuple AND the type of y is in our tuple.
    # If *either* of them is NOT in the tuple, the 'if' condition will be True.
    if not (type(x) in allowed_types and type(y) in allowed_types):
        # It means one of them wasn't an allowed number type.
        return -1

    # If the code reaches here, both are numbers.
    # 'temp' variable to hold one value while we swap.
    
    # This uses commas to separate items. print() adds a space automatically.
    print("Original values: x =", x, ", y =", y)
    
    # 1. Store the value of x in a temporary place
    temp = x
    
    # 2. Put the value of y into x
    x = y
    
    # 3. Put the original value of x (which is in 'temp') into y
    y = temp
    
    # Print the swapped values
    # We can use the same comma method here
    print("Swapped values: x =", x, ", y =", y)
    
    # Return the new (swapped) values
    return x, y


# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17

#Task 2: Scenario 1 ('Apple', 10)
result_apple = swap("Apple", 10)
print(f"Function returned: {result_apple}")

#Task 2: Scenario 2 (9, 17)
swap(9, 17)







