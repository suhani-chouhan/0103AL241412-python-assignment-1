# Exam Result Analyzer
# Input marks of 5 subjects:
# • Fail if any subject < 33
# • Division:
# o ≥60% → First
# o 50–59 → Second
# o 40–49 → Third.
hindi = int(input("enter the marks of hindi :"))
english = int(input("enter the marks of english :"))
maths = int(input("enter the marks of maths :"))
sst = int(input("enter the marks of sst :"))
science = int(input("enter the marks of science :"))
percentage = (((hindi+ english + maths+ science +sst)*100)/500)
if hindi < 33 or english < 33  or maths <  33 or sst < 33 or science < 33:
    print("Fail.. ")
elif percentage >=60:
    print("First Division")
elif percentage >=50:  
    print("second Division") 
elif percentage >=40:  
    print("Third Division")  
else:
     print("pass only")      