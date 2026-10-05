a=input()
nCount=0
vCounter=0
for ch in a:
    if ch.lower() in "aeiou":
        vCounter+=1
    elif ch.isdigit():
        nCount+=1
print("Vowels: ",vCounter)
print("Numbers:",nCount)            