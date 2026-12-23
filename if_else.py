area=int(input())                          #1st problem
peri=10**18
length=1
while length*length<=area:
    if area%length==0:
        brea=area//length
        if peri>2*(length+brea):
            peri=2*(length+brea)
    length+=1
print(peri)



x,y=map(int,input().split())           #2nd problem
cost=x*100
if y>x:
    cost+=(y-x)*150
print(cost)


N=int(input())                       #3rd problem
if N%3==0:
    print("yes")
else:
    print("No")

N,K = map(int,input().split())      #4th problem
a= N*100
b= N*60+K
if a>b:
    print((N*60)+K)
else:
    print(N*100)
