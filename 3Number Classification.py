# Number Classification
# Input number:
# • Positive/Negative/Zero
# • Even/Odd
# • Divisible by both 3 and 5.

number = int (input("Enter a number :"))
if number == 0 :
    print("zero")
elif number >0 :
    print("positive")
else :
    print("negative")
if number%2 == 0:
    print("Even")
else :
    print("odd")
if number % 3 ==0 and number %5 == 0:
    print("Divisible by both 3 and 5")   
else:
    print("Not ..!Divisible by both 3 and 5")           
        
        