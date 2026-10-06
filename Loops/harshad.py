num=int(input())
temp=num
sum=0
while num!=0:
    a=num%10
    sum+=a
    num//=10
if temp%sum==0:
    print("Harshad number")
else:
    print("Not a harshad number")    
    