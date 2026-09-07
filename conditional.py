marks=int(input())
attendance=int(input())
backlogs=int(input())
if marks>=75 and attendance>=80 and backlogs==0:
    print("Eligible for Scholarship")
else:
    print("Not Eligible")