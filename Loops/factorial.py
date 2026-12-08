a=[9,6,3,5,9]

for j in range (len(a)-1):
        if a[j]>a[j+1]:
            a[j],a[j+1]=a[j+1],a[j]
print(a)
print(len(a))