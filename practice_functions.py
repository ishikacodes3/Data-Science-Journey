def calculatesum(a,b):       #1st 
    return a+b
print(calculatesum(10,2))

def calculatesum():
    a=10
    b=2
    return a+b
print(calculatesum())

# RECURSION
#it is calling same function again and again
a=int(input())                                #factorial by for loop
fact=1
for i in range(1,a+1):
    fact*=i
print(fact)

n=int(input())                  #my try
fact=1
def fact(n):
    n*fact(n-1)
print(fact(3))

def fact(n):                   #this is correct way
    if n==1:
        return 1
    return n*fact(n-1)
print(fact(5))


def fibonacci(n):               #fibonacci
    if n==0:
        return 0
    if n==1:
        return 1
    return fibonacci(n-1)+fibonacci(n-2)
print(fibonacci(4))
    
      
def power(i,n):                     #power
    if n==1:
        return i*1
    return 2*power(i,n-1)
print(power(2,4))


def sum(n):
    while n>0:
      rem+=n%10
      n=n//10
    if n==0:
        n=rem
    return sum
