n=int(input())                    #1st
for i in range(1,n+1):
    # if i%3==0 and i%5==0:
    if i%15==0:
        print(i,end=" ")

n=int(input())                    #2nd
sum=0
for n in range(1,n+1):
    if n%2==0:
        sum+=n
print(sum)


n=int(input("enter the no. :"))                                   #3rd
odd=0
even=0
for n in range(1,n+1):
    if n%2==0:
        even+=n
    else:
        odd+=n
print("sum of even no. is :",even)
print("sum of odd no. is :",odd)
 
