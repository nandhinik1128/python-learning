n=int(input())
lar=n
small=n
for i in range(4):
    n=int(input())

    if n>lar:
        lar=n
        
    if small>n:
        small=n    
print(lar)  
print(small)      

