def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """
    
    # Check if the key is already in the dictionary
    if key in dct:
        # If it exists, print the original value
        print(f"Key '{key}' already exists. Original value was: {dct[key]}")
    
    # Update the key with the new value
    dct[key] = value
    
    # Return the updated dictionary
    return dct


# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
# - {}, "name", "Alice"
# - {"age": 25}, "age", 26

print("--- Scenario 1: New Key ---")
dict1 = {}
print(f"Original dictionary: {dict1}")
updated_dict1 = update_dictionary(dict1, "name", "Alice")
print(f"Updated dictionary: {updated_dict1}")
# Expected: {'name': 'Alice'}

print("\n--- Scenario 2: Existing Key ---")
dict2 = {"age": 25}
print(f"Original dictionary: {dict2}")
updated_dict2 = update_dictionary(dict2, "age", 26)
print(f"Updated dictionary: {updated_dict2}")
# Expected: (Prints "Key 'age' already exists...")
# Expected: {'age': 26}
