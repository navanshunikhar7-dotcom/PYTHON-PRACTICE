n=int(input("enter the number"))    # n can be 7 ,19,3
count=0
for i in range(1,n+1):
    if n%i==0:
        count=count+1
if count==2:
    print("prime")          

else:
    print("not prime")
