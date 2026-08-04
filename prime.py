A=int(input("Enter The Value Of A: "))
count=0
for i in range(1,A+1):
    if A%i==0:
        count+=1
if count==2:
    print("The Number Is Prime:",A)
else:
    print("The Number Is Not Prime:",A)