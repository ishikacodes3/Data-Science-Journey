# t=int(input())
# for i in range(0,t):                        # maximize the amount of pizza per rupee spent
#     A,B=map(int,input().split())
#     #AREA//PRICE
#     areaA=10*10
#     areaB=15*15
#     if areaA/A>areaB/B:
#         print("Small")
#     elif areaA/A<areaB/B:
#         print("Large")
#     else:
#         print("Equal")

# T=int(input())                             #jenga night
# while T>0:
#     N,X=map(int,input().split())
#     if X>=N:
#         if X%N==0:
#             print("yes")
#         else:
#             print("no")
#     else:
#         print("no")
#     T-=1


 #  function 
 # def function

# def calculatesum(a,b):          #a,b-parameters
#     print(a+b)
# #calling of a function
# calculatesum(4,6)     #arguments  
# calculatesum(4,3) 
# calculatesum(6,6) 

# def prime(n):              #prime no.
# count=0
# for i in range(1,n+1)
#     if n%i==0:
#         count+=1
# if count==2:
#     print("prime")
# else:
#     print("not a prime no.")
# prime(3)


def composite(a,b):
    for j in range(a,b+1):
        count=0 
        for i in range(1,j+1):
            if j%i==0:
                count+=1
        if count>2:
            print(j) 
composite(3,7)


