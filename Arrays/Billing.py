a=["Biscuit","Yippee","Tomato","Potato","Rice"]
b={"Biscuit":10,"Yippee":12,"Tomato":20,"Potato":35,"Rice":40}
user=int(input())
while(user!=3):
 print("=========================================") 
 print("BILLING SYSTEM")
 print("=========================================")
 print("1.Add")
 print("2.Remove")
 print("3.Exit")
 user=int(input())
 if user==1:
  add=input()
  a.append(add)
  print("Item added successfully")
  print(a)
 elif user==2:
   rem=input()
   a.remove(rem)
   print(a)
else:
 print(a)
 print("Thank You for shopping!")





