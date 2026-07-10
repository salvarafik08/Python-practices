array1=[1,7,9,4,0]
array2=[6,7,4,0,2]
merged=array1 + array2
merged.sort()
print(merged)

#METHOD 2
arr1 = [0, 3, 4, 31]
arr2 = [4, 6, 30]

i = 0
j = 0
result = []

while i < len(arr1) and j < len(arr2):
    if arr1[i] <= arr2[j]:
        result.append(arr1[i])
        i += 1
    else:
        result.append(arr2[j])
        j += 1

while i < len(arr1):
    result.append(arr1[i])
    i += 1

while j < len(arr2):
    result.append(arr2[j])
    j += 1

print(result)