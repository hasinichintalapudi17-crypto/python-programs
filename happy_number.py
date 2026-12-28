def getsum(n):
    sum=0
    while n>0:
        r=n%10
        sum+=r*r
        n//=10
        return sum
    
n=int(input())
while n!=1 and n!=4:
    n=getsum(n)
if n==1:
    print("Happy Number")
else:
    print("Not Happy Number")