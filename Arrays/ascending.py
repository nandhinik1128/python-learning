a=[4,5,2,8,1,3]
sml=[]

for i,n in enumerate(a):
    if n<a[i+1]:
       sml.append(n)
    
    