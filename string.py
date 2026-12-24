X=int(input())             #1st problem
if X<=60:
    print("yes")
else:
    print("no")


T=int(input())                   #this is correct
N,M=map(int,input().split())
A=input()
B=input()
while T>0:
    st=""
    if N<M:
        for i in range (0,N):
            if A[i]==B[i]:
                st+=(A[i])
        print(st)
    T-=1  


# #length of string - len(string)                #2nd problem
A=input()
#length=len(A)
if A[0]=='s' or A[3]=='s':
    print("yes")
else:
    print("no")



T=int(input())            #4th problem
while T>0:
    N,M=map(int,input().split())
    A=input()
    B=input()
    st=""
    leng=0
    if N<M:
        leng=N
    else:
        leng=M
    for i in range (0,leng):
        if A[i]==B[i]:
            st+=(A[i])
        else:
            break
    T-=1
    print(st)






T=int(input())
while T>0:
    breaks=0
    N=int(input())
    while N>0:
        x=1
        while x*x<=A:
          if x*x<=A:
            breaks+=1
            x+=1
        N-=1
    T-=1
print(breaks)
