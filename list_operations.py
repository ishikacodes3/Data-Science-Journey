x=list(map(int,input().split()))
n=len(x)
for i in range(0,n):
    print(x[i])

x=[1,2,3,4]
for each loop:
for value in x:
    print(value)

#function-
# 1.Adding of a element

#        a.append
x=[1,2]
x.append(10)
print(x)

        #b.insert

x=[1,2]         #1st
x.insert(0,10)
print(x)

x=[1,2]         #2nd
x.insert(45,10)
print(x)

x=[1,2]         #3rd
x.insert(2,10)
print(x)

      # extend
x=[1,2]         
x.extend(["adfd","dsasd"])
print(x)
        
# 2.Deleting of a element
     
     #a.remove

x=[1,2,3,5]         
x.remove(3)
print(x)


x=[1,1,2,3,3,5,1]         
x.remove(1)
x.remove(3)
print(x)

# in first line u have to take a integer n from a input then u have
# to take n element in a same line in input then u have to take a single element 
#from a input in next line and remove all occurance of it 
n=int(input())
a=list(map(int,input().split()))
x=int(input())
for i in range(0,n):
    if a[i]==x:
        a.remove(x)
        n=n-1
print(a)



   #pop() - {remove element from last}

x=[1,2]         
x.pop()
print(x)

      #pop(index) {remove the particular index value}
x=[1,2]         
x.pop(0)
print(x)

      #c.clear()
x=[1,2]         
x.clear
print(x)

# # 3.Updation of a element
x=[1,2]         
x.extend(["adfd","dsasd"])
x[2]=22
print(x)

#sort()
x=[11,3,0,5,6]     #1st    
x.sort()
print(x)

x=[11,3,0,"aditya"]         #2nd
x.sort()
print(x)

x=["Ab","AB"]         #3rd
x.sort()
print(x)

            #2.reverse()
x=["Ab","AB","abc"]         
x.reverse()
print(x)

          #3.index
x=["Ab","AB","abc"]         
print(x.index("Ab"))

x=["Ab","AB","abc"]         
print(x.count("Ab"))





# Find the sum of first N natural numbers.
# Find the factorial of a number.
n=int(input())
for i in range(1,n+1):
    print()
