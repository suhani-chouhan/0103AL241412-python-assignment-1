# Check whether two strings are anagrams. Example: "listen" & "silent"
s1 = input("enter first string: ")
s2 = input("enter second string: ")

# if sorted(s1)==sorted(s2):
#     print("Anagram")
# else:
#     print("Not Anagram")
#
freqs1 = {}
freqs2 = {}  
for ch in s1:
    freqs1[ch] = freqs1.get(ch,0)+1  
for ch in s2 :
    freqs2[ch] = freqs2.get(ch,0)+1
if freqs1 == freqs2 :
    print ("anagram") 
else:
    print("not anangram")           
    