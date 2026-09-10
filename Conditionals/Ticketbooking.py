age=int(input())
day=input()
tick=int(input())
ticket=200
if age<12:
    ticket=ticket*0.5
elif age>=12 and age<=59:
    ticket=ticket
else:
    ticket=ticket*0.3
if day=="sunday" or day=="sat":
    ticket=ticket*0.8
result=ticket*tick
print(result)    

