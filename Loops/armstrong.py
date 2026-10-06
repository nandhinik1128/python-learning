a=int(input())
temp=a
sum=0
while a!=0:
    b=a%10
    v=b*b*b
    sum+=v
    a//=10
print(sum)
if temp==sum:
    print("Armstrong number")