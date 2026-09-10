try:
 tem=int(input())
 if tem<0:
  print("Freezing")
 elif tem>=0 and tem<=20:
  print("Cold")
 elif tem>=21 and tem<=35:
  print("Normal")
 else:
  print("Hot")  
except ValueError:
 print("Invalid Input.")
