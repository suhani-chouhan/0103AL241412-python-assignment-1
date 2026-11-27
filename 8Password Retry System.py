# Password Retry System: Allow max 3 attempts and Block after 3 failures.
correct_password = "python123"
attempts = 0
while attempts < 3:
    password=input("enter password: ")
    if password == correct_password:
        print("Login Successful!")
        break
    else:
        attempts += 1
        print("incorrect Password!")
        print("attempts remaining:",3-attempts)
if attempts == 3:
    print("Account Blocked!")