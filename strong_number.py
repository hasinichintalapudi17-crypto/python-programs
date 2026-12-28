num=int(input())
n=num
total=0
while n>0:
    rem=n%10
    fact=1
    for i in range(1,rem+1):
        fact=fact*i
    total+=fact
    n=n//10

if num==total:
    print("Strong Number")
else:
    print("Not Strong number")