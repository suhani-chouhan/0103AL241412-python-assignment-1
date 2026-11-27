# Remove duplicate characters from a string.
s = input("enter the string :")
result = ""
for ch in s:
    if ch not in result:
        result = result + ch
print(result)        
