num1=int(input())
num2=int(input())
num3=int(input())
num4=int(input())
if num1>num2:
    largest=num1
    second=num2
else:
    largest=num2
    second=num1
if num3>largest:
    second=largest
    largest=num3
elif num3>second:
    second=num3  
if num4>largest:
    second=largest
    largest=num4
elif num4>second:
    second=num4
if num1<num2 and num1<num3 and num1<num4:
    lowest=num1
elif num2<num1 and num2<num3 and num2<num4:
    lowest=num2
elif num3<num1 and num3<num2 and num3<num4:
    lowest=num3
else:
    lowest=num4 
print(largest)
print(second)
print(lowest)           

