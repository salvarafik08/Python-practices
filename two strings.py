def is_anagram(str1, str2):
    return sorted(str1) == sorted(str2)
print(is_anagram("listen", "silent"))



#method 2
str1 = "listen"
str2 = "silent"     

if sorted(str1) == sorted(str2):
    print("Anagram")    
else:
    print("Not Anagram")