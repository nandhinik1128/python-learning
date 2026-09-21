import sys
num1=int(input())
num2=int(input())
flag=0
if num1==1:
    num1=2

for i in range (num1,num2+1,1):
    flag=0
    for j in range(2,num2,1):
        if i%j==0:
            flag=1
            exit
        else:
            flag=0
    if flag==0:
                print(i)               