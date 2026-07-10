arr = [8,11,3,4,8,99,4]

maximum = arr[0]
for num in arr:
    if num>maximum:
        maximum=num

print("maximum number in the array is:", maximum)
