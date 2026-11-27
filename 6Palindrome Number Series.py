# Palindrome Number Series: Print all palindrome numbers (same forward/backward) between
# given range.
start =int(input("enter starting range: "))
end =int(input("enter ending range: "))

print("Palindrome numbers are:")

for num in range(start, end + 1):
    temp = num
    reverse = 0

    while temp>0:
        digit = temp%10
        reverse = reverse*10+digit
        temp //=10

    if num == reverse:
        print(num, end=" ")