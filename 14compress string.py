# Compress string: "aaabbc" → "a3b2c1"
s = input("enter the string :")
freq={}
for ch in s:
    freq[ch] = freq.get(ch,0)+1  
result =""
for ch, count in freq.items():
    result = result + ch + str(count)
print(result)