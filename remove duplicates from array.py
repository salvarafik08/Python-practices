arr = [1,2,3,3,4,4,5,6,7,8,9,9]
unique = []
for i in arr:
    if i not in unique:
        unique.append(i)
    
print(unique)