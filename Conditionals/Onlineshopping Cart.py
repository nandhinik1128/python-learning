import sys
try:
 age=int(input())
 order_amnt=float(input())
 mem=input()
 coupon=input()
 discount=0
 discount1=0
 discount2=0
 if age<18:
  
  print("Only adults can place this order")
  sys.exit()
 else:
  if order_amnt<500:
   discount=0
   
  elif order_amnt>=500 and order_amnt<=1999.99:
   discount=5
  elif order_amnt>=2000 and order_amnt<=4999.99:
    discount=10
  elif order_amnt>=5000:
    discount=15
 if mem=='yes':
    discount1=5
 if coupon=='yes':
   discount2=200  
   
 print(f"Discount Percentage: {discount+discount1}%")

 print(f"Coupon discount: {discount2}") 
 dis= (discount+discount1)/100
 result=order_amnt*(dis)  


 result1=order_amnt-result
 final=result1
 if coupon=='yes':
  final=result1-200

 print(f"Final amount: {final:.2f}")
except ValueError:
 print("Invalid input")