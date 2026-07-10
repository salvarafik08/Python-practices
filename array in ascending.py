arr=[7,3,9,1,5]

n=len(arr)

for i in range(n):
    for j in range(n-i-1):
        if arr[j]>arr[j+1]:
            arr[j],arr[j+1]=arr[j+1],arr[j]

print(arr)


#method 2
arr=[7,3,9,1,5]
arr.sort(reverse=True)
print(arr)