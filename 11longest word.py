# Find the longest word in a sentence.
s = input("enter the sentence :")
words = s.split()
longest = ""
for word in words :
    if len(str(word))> len(str(longest)):
        longest= word
print ("the longest word in a sentence is : ",longest) 
       