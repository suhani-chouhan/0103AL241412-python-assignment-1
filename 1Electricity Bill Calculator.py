# Electricity Bill Calculator
# a) Units consumed input.
# b) Calculate bill:
#     a. First 100 units → ₹5/unit
#     b. Next 200 units → ₹7/unit
#     c. Above 300 → ₹10/unit
# c) Add 5% surcharge if bill > ₹2000.
units = float(input("enter the total units of electricity :"))
bill=0
surcharge=0
if units<=100:
    bill = units*5
elif units <= 300 :
    bill= ((100*5)+(units-100)*7)
else:
    bill = (100*5)+(200*7)+((units-300)*10)
if bill > 2000:
       surcharge = bill*(5/100) 
print(f"Final Electricity Bill: ₹{bill+surcharge}")     
   
         
    