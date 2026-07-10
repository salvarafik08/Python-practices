terms = int(input("Enter number of terms: "))

a = 0
b = 1

for i in range(terms):
    print(a, end=" ")

    next_num = a + b
    a = b
    b = next_num
