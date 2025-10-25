def check_divisibility(num, divisor):
    """
    Task 1
    - Create a function to check if the number (num) is divisible by another number (divisor).
    - Both num and divisor must be numeric.
    - Return True if num is divisible by divisor, False otherwise.
    """
    
    # Check if both inputs are numeric (int, float, or complex)
    allowed_types = (int, float, complex)
    if type(num) not in allowed_types or type(divisor) not in allowed_types:
        print("Error: Both inputs must be numeric.")
        return None # Return None or an error message
        
    # Check for division by zero
    if divisor == 0:
        print("Error: Cannot divide by zero.")
        return None 
    
    # Check for divisibility using the modulo operator
    if num % divisor == 0:
        return True
    else:
        return False


# Task 2
# Invoke the function "check_divisibility" using the following scenarios:
# - 10, 2
# - 7, 3

print("--- Scenario 1: 10, 2 ---")
result1 = check_divisibility(10, 2) #define result
print(f"Is 10 divisible by 2? {result1}")
# Expected: True

print("\n--- Scenario 2: 7, 3 ---")
result2 = check_divisibility(7, 3) #define result
print(f"Is 7 divisible by 3? {result2}")
# Expected: False
