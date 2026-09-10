#to print the range pattern from 6 to 1 and then decreases like 5 to 1 and then 4 to 1 and then atlast 1
for i in range(1,7):
    j=7
    for j in range(j-i,0,-1):
        print(j,end=" ")
    print("\n")    