# 2. Loan Approval System
# Conditions:
    # • Salary ≥ ₹30k
    # • Credit score ≥ 700
    # • Age between 21–60
# Output:
# • Approved / Conditionally Approved / Rejected.
salary = float(input("enter the monthly salary:"))
credit_score = int(input("enter the creadit score:"))
age = int(input("enter the age :")) 
if salary >= 30000 and credit_score >= 700 and 60>=age>=21 :
    print("loan Approved")
elif salary >= 30000 and 60>=age>=21 and credit_score >= 650 and credit_score < 700:
    print("loan Conditionally approved")
else :
        print("loan Rejected")