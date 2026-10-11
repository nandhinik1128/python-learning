a=[10,20,30]
a.append(40)
a.insert(0,12)#index and value
a.extend([12,34])#inxexand value
a.remove(10)#value
a.pop()#remove the last index value
print(a)
print(a.index(12))
# print(a.sort())
# a.sort()
print(sorted(a))
print(a)
b=a.copy()
print(b)
b.sort()
print(b)
print(a)
print(a.reverse())
print(a.count(12))
print(any(a))#it returns if it has any nnumber-1 and not any number-0
#sort--list
#sorted--list,tuple
d={"Nandhini":34,"Selva":45}
print(d["Selva"])
a=(2,3,4,5)
'''print(a.sort()) 
this is not valid as it is used for tuple'''

def love(e,r,t=0):
    print("Hi LOveeeee")
    return e+r*t
print(love(a[0],a[3]))

'''Global varialble---full
Local variable--- limited'''


