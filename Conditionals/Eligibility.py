age=int(input())
marks=int(input())
att=int(input())
if age>=18 and marks>=50 and att>=75:
    if marks>=90:
        print("Excellent")
    else:
        print("Eligible")
else:
    print("Not Eligible")        