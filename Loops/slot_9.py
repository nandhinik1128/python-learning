n=int(input())
sum=0
sum1=0
for i in range(1,n+1,1):
    if i%2==0:
        print(i,end=" ")
        sum+=i
print(f"\n{sum}")
for i in range(1,n+1,1):
    if i%2!=0:
        print(i,end=" ")
        sum1+=i
print(sum1)
        