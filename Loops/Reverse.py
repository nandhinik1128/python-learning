num=int(input())
sum=0
while num!=0:
    a=num%10
    sum=sum*10+a
    num//=10# / performs Float division where as // is correct
print(sum)
