# Print numbers from 1 to 100.
for i in range(1,101,1):
    print(i)
# Print only even numbers from 1 to 50.  
for i in range(1,51,1):
    if i%2==0:
     print(i)
#Find the sum of numbers from 1 to n.
num=int(input())
sum=0
for i in range(1,num+1,1):
    sum+=i
    print(sum)
#Count how many numbers are divisible by 3.
n=int(input())
total=0
for i in range(1,n,1):
   if i%3==0:
      total=total+1
print(total)      