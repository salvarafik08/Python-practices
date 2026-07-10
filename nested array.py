def find_max(arr):
    maximum = float('-inf')  # Initialize maximum to negative infinity

    for item in arr:
        if isinstance(item, list):
            maximum = max(maximum, find_max(item))
        else:
            maximum=max(maximum,item)
    return maximum

arr = [1, 2, [3, 4, [5, 6]], 7, 8]

print("Maximum number in the nested array is:", find_max(arr))