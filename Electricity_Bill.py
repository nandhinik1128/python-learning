units=int(input())
if units<=100:
   charge= units*2
elif units>100 and units<=200:
   charge=units*3
elif units>200 and units<=300:
   charge=units*5
else:
   charge=units*7   
print(charge)      