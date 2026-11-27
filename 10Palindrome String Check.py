# Palindrome String Check: Check whether a string is palindrome (ignore spaces & case).
string = input("enter the string :")
s=string.replace(" ","")
if s == s[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")
