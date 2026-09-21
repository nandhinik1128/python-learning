age=int(input())
status=input()
if age<5 and age>0:
    amnt=0
    print("Free")
elif age>=60:
    amnt=150
else:
    amnt=250
if status=='student':
    amnt=amnt-150
print("Amount: ",amnt);                
