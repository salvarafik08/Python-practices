def check (arr1 , arr2):
    sqaured= []
    for num in arr1:
        sqaured.append(num*num)
    return sorted(sqaured) == sorted(arr2)

print(check([1,2,3,4], [1,4,9,16]))

 #method 2
arr1 = [1, 2, 3]
arr2 = [1, 4, 9]

result = True

for num in arr1:
    if num * num not in arr2:
        result = False
        break

print(result)