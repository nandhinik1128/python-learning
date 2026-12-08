a=9
sum=9
result=0
for i in range(1,5,1): 
    result+=sum
    a=a-1
    print(sum,end="+")
    sum=sum*10+a

print(sum)
print(result,"\n")