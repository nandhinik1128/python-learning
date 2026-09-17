n=int(input())
positive=0
negative=0
zero=0
for i in range(1,n+1):
    num=int(input())
    if num<0:
        negative+=1
    elif num>0:
        positive+=1
    else:
        zero+=1        
print("Positive: ",positive)
print("Negative: ",negative)
print("Zer0: ",zero)        