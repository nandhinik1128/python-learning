bill=float(input())
tax=float(input())
people=int(input())
taxamnt=bill*tax/100
total=bill+taxamnt
if total>=5000:
  total1=  total*0.15
  total2=total-total1
elif total>=2500 and total<5000:
  total1=  total*0.1 
  total2=total-total1 
else:
  total1=total
  total2=total
print(f"Total Bill: {total:.2f}") 
print(f"Discount Bill: {total1:.2f}")
print(f"Final Bill:{total2:.2f}")
amnt=total2/people
print(f"Amount Per Person: {amnt:.2f}")
