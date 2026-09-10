amnt=int (input())
mem=int(input())
deld=int(input())
if amnt>=5000:
    amnt1=amnt*0.20
    amnt=amnt-amnt1
elif amnt>=2000 and amnt<5000:
    amnt1=amnt*0.1
    amnt=amnt-amnt1
else:
    amnt1=0.00
if mem==1:
    de=0
    amnt=amnt
elif mem==2:
    if deld<=5:
        de=50
        amnt=amnt+de
    else:
        de=100
        amnt=amnt+de
else:
    print("Invalid")        
print(f"Discount Amount: {amnt1:.2f}")  
print(f"Delivery charge: {de:.2f}")
print(f"Final amount: {amnt:.2f}")
   
   


