n=int(input())
while(n>1):
    ans=0
    while(n>0):
        rem=n%10
        n=n//10
        ans+=(rem*rem)
    n=ans
if n==1:
    print(True)
else:
    print(False)
