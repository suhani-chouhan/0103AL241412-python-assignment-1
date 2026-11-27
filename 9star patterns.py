# Print different star patterns (triangle, pyramid, diamond).
# pattern 1
# N = 5
# *
# **
# ***
# ****
# *****
n = int ( input ("enter no:"))
for i in range(n):
    for j in range(i+1):
        print("*",end="")
    print()
            
# pattern 2
# n=5
#     *
#    ***
#   *****
#  *******
# ********* 
a = int ( input ("enter no:"))     
for i in range(a):
            for j in range(a-i-1):
                print(" ",end="")
            for j in range(2*i+1):
                print("*",end="")
            print()      
            
# pattern 3
# n=5
# *********
#  *******
#   *****
#    ***
#     *
b = int ( input ("enter no:"))  
for i in range(b):
    print(' ' * i + '*' * (2 * (b - i) - 1))
    # for j in range(i):
    #     print(" ", end="")
    # for k in range(2 * (b - i) - 1):
    #     print("*", end="")

    print()
         