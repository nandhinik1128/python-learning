cgpa=float(input())
income=int(input())
attendnance=float(input())
arrears=int(input())
if cgpa<6.0 and attendnance<75 or arrears>=2:
    print("Not Eligible")
elif cgpa>=8.5 and income<=300000 and attendnance>=90 or arrears==0:
    print("Full Scholarship")
elif cgpa>=7.5 and income<=5000000 and attendnance>=80 or arrears<=1:
    print("Half Scholarship")      
else:
    print("Eligible for Merit considerations")