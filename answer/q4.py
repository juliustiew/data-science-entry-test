def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    
    # Check if s is a string
    if type(s) is not str:
        print("Error: Input must be a string.")
        return None
        
    # Reverse the string using slice notation
    # s[::-1] means "start at the end, go to the beginning, step by -1"
    reversed_s = s[::-1]
    
    # Return the reversed string
    return reversed_s


# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"

print("--- Scenario 1 ---")
original1 = "Hello World" #define original string
reversed1 = string_reverse(original1) #reverse the string
print(f"Original: '{original1}'")
print(f"Reversed: '{reversed1}'")
# Expected: 'dlroW olleH'

print("\n--- Scenario 2 ---")
original2 = "Python" #define original string
reversed2 = string_reverse(original2) #reverse the string
print(f"Original: '{original2}'")
print(f"Reversed: '{reversed2}'")
# Expected: 'nohtyP'

