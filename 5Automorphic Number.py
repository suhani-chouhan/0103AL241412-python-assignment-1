# 1. Automorphic Number
# • Check whether square of number ends with same number.
# • Example: 25**2 = 625 → Automorphic.

# num = int (input("enter the number:"))
# square = num**2
# ld = square % 10**len(str(num))   
# if ld == num :
#     print ("automorphic no ")
# else:
#     print("the no is not automorphic")    

num = int(input("Enter the number: "))
square = num ** 2
temp = num
automorphic = True
while temp > 0:
    digit1=temp % 10
    digit2= square % 10

    if digit1!=digit2:
        automorphic = False
        break

    temp //=10
    square //=10

if automorphic:
    print("Automorphic Number")
else:
    print("Not an Automorphic Number")
    