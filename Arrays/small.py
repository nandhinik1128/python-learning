arr=list(map(int,input().split()))
small=arr[0]
for i in range(len(arr)):
    if small>arr[i]:
        small=arr[i]
print(small)