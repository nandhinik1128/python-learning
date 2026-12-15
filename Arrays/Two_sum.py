a=[7,4,2,1,56,1,34]
target=8
result=[]
for i in range (len(a)):
 for j in range(i+1,len(a)-1):
        if a[i]+a[j+1]==target:
            result.append(i)
            result.append(j+1)

            break
 
print(result)

