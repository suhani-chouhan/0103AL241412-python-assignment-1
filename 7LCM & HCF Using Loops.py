# LCM & HCF Using Loops (without built-in functions.)

num1 =int(input("Enter first number: "))
num2 =int(input("Enter second number: "))

# finding HCF
i = 1
hcf = 1

while i<=num1 and i<=num2:
    if num1 % i == 0 and num2 % i == 0:
        hcf = i
    i += 1

# finding LCM
lcm = num1 if num1>num2 else num2

while True:
    if lcm%num1 == 0 and lcm % num2 == 0:
        break
    lcm += 1

print("HCF =", hcf)
print("LCM =", lcm)