s="Python nandhinii"
vo=0
co=0
for ch in s:
    if ch.isalpha():
       if ch in "aeiou":
           vo+=1
       else:
           co+=1
print(vo,co)
