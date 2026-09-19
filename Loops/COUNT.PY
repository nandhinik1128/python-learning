COUNT=0
num=int(input())
while num!=0:
    a=num%10
    COUNT+=1
    num//=10
print(COUNT)    
