def find_first_negative(lst):
    """
    Task 1
    - Create a function that finds the first negative number in a list (lst).
    - Return the first negative number if found, otherwise return "No negatives".
    - Use a while loop to implement this.
    """
    
    # Check if lst is a list
    if type(lst) is not list:
        print("Error: Input must be a list.")
        return None
    
    # Initialize an index for the while loop
    i = 0
    
    # Loop while the index is less than the length of the list
    while i < len(lst):
        num = lst[i]
        
        # Check if the item is a number (int or float) and is negative
        if (type(num) is int or type(num) is float) and num < 0:
            # If it is, return it immediately
            return num
            
        # Move to the next item
        i = i + 1
        
    # If the loop finishes, no negative numbers were found
    return "No negatives"


# Task 2
# Invoke the function "find_first_negative" using the following scenario:
# - [3, 5, -1, 7, -2, 8]
# - [2, 10, 7, 0]

print("--- Scenario 1: [3, 5, -1, 7, -2, 8] ---")
list1 = [3, 5, -1, 7, -2, 8] #define the list
result1 = find_first_negative(list1)
print(f"List: {list1}")
print(f"First negative: {result1}")
# Expected: -1

print("\n--- Scenario 2: [2, 10, 7, 0] ---")
list2 = [2, 10, 7, 0] #define the list
result2 = find_first_negative(list2)
print(f"List: {list2}")
print(f"First negative: {result2}")
# Expected: "No negatives"
