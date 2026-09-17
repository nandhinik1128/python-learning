n=int(input())
first=int(input())
largest=first
second=None
for i in range(n-1):
    num=int(input())
    if num>largest:
        second=largest
        largest=num
    elif num!=largest and (second is None or num>second):
        second=num
if second is None:
    print("Invalid input")
else:
    print("Second Largest: ",second)                
            