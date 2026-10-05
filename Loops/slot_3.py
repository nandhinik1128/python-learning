s=input()
vC=0
Cc=0
nc=0

for ch in s:
    if ch.lower() in "aeiou":
        vC+=1
    elif ch.lower() in "bcdfghjklmnpqrstvwxyz":
        Cc+=1
    elif ch.isdigit():
        nc+=1
print("Vowel:",vC)
print("Consonant:",Cc)
print("Numbers:",nc)              