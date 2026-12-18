n=int(input())
count=0
for i in range(1,n+1,1):
      f1 , f2 , f3 = map(int,input().split())
      if f1+f2+f3>=2:
        count+=1
print(count)

# Find the sum of all odd numbers from 1 to N.
n=int(input())                    #3rd
sum=0
for n in range(1,n+1):
    if n%2!=0:
        sum+=n
print(sum)
 
# Print all numbers between 1 and N that are divisible by both 3 and 5.
n=int(input())                    #1st
for i in range(1,n+1):
    # if i%3==0 and i%5==0:
    if i%15==0:
        print(i,end=" ")

# Find the sum of all even numbers from 1 to N.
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
 
#print the cubes of all numbers from 1 to N.
n=int(input("enter the no. :"))         #4th
for n in range(1,n+1):
    print(n*n*n,end=" ")

# jb tk no.  ke digits ka sum 10 se bda hoga tb tk loop chlega
# n=int(input("enter a no. :"))
# while n>=10:
#     rem=n%10
#     n=n//10
       
