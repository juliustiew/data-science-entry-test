def find_and_replace(lst, find_val, replace_val):
    """
    Task 1
    - Create a function that searches for all occurrences of a value (find_val) in a given list (lst) and replaces them with another value (replace_val).
    - lst must be a list.
    - Return the modified list.
    """
    
    # Check if lst is actually a list
    if type(lst) is not list:
        print("Error: The first item provided is not a list.")
        return None # Or return an empty list, e.t.c

    # Loop through the list by its index
    # range(len(lst)) gives us numbers from 0 up to the end of the list
    for i in range(len(lst)):
        # At each index 'i', check if the value matches what we want to find
        if lst[i] == find_val:
            # If it matches, replace it
            lst[i] = replace_val
            
    # Return the list that has been changed
    return lst


# Task 2
# Invoke the function "find_and_replace" using the following scenarios:
# - [1, 2, 3, 4, 2, 2], 2, 5
# - ["apple", "banana", "apple"], "apple", "orange"

print("--- Scenario 1 ---")
scenario1_list = [1, 2, 3, 4, 2, 2] #define scenario 1
modified_list1 = find_and_replace(scenario1_list, 2, 5)
print(f"Original list: [1, 2, 3, 4, 2, 2]")
print(f"Modified list: {modified_list1}")
# Expected: [1, 5, 3, 4, 5, 5]

print("\n--- Scenario 2 ---")
scenario2_list = ["apple", "banana", "apple"] #define scenario 2
modified_list2 = find_and_replace(scenario2_list, "apple", "orange")
print(f"Original list: ['apple', 'banana', 'apple']")
print(f"Modified list: {modified_list2}")
# Expected: ['orange', 'banana', 'orange']

