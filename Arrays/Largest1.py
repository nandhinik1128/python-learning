arr=list(map(int,input().split()))
lar=arr[0]
for i in range(len(arr)):
    if lar<arr[i]:
        lar=arr[i]
print(lar)        

