units=int(input())
cus_type=int(input())
if units<=100:
    charge=units*2;
elif units>100 and units<=200:
    charge=units*3
else:
    charge=units*5  
if cus_type==1:
    charge1=charge*0.10
    charge=charge-charge1
elif cus_type==2:
    charge=charge
else:
    print("Invalid type")  
charge=int(charge)      
print(charge);    