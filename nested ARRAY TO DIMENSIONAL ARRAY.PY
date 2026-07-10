def flatten(arr):
    result = []

    for item in arr:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)

    return result


arr = [1, [2, 3], [4, [5, 6]], 7]

print(flatten(arr))