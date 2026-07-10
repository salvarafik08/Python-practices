""" string = input("Enter a string: ")
Count = 0
for i in string:
    if i == 'a' or i == 'e' or i == 'i' or i == 'o' or i == 'u':
        Count += 1
print("Number of vowels in the string is:", Count)
"""

string = input("Enter string: ")

count = {}

for ch in string:
    if ch in count:
        count[ch] += 1
    else:
        count[ch] = 1

print(count)
