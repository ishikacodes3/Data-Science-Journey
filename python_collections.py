#TUPLE - tuple is a type of collection which is immutable.
# example,adhar card no.
#                  CHARACTERISTICS OF TUPLE
# 1.TUPLE is ordered
# 2.It is immutable
# 3.Can store duplicate values
# 4.store different data type
# 5.Define/Initialize by curly braces
# t=(1,2,3,4,5)
# # print(t[0])
# t[1]=3
# print(t)
# two function - 1.print(t.index(value))
#                 2.count - print(t.count(vale))

t=(1,2,3,4,5)
print(t.index(3))
t=(2,2,3,3,2,4,5)
print(t.count(2))

#Difference between tuple and list
#tuple mutable ,list immutable
#tuple needs less memory to store than list
#tuple define by curly braces and list by square bracket

#DICTIONARY
# 2.we Initialize Distionary with braces
# 1.Distionary stores values in key value pairs -
student={
   "name":"Aditya",
    "age":21,
    "Stu_id":28728238,
    "fathl":"sdd"
   }
print(student["age"])

#CHARACTERISTICS OF DICTIONARY
#1.it is ordered but can't contain the concept of keys become indexes
#2.it is mutable
#In it keys are unique but values can be same
student={
   "name":"Aditya",
    "age":21,
    "Stu_id":28728238,
    "fathl":"sdd"
   }
student["age"]=34
print(student.keys())
print(student.values())

#input of tuple
# t=tuple(map(int,input().split()))

#input of dictionary
n=int(input())
dict={}
for i in range(0,n):
    key,value=input().split()
    dict[key]=value
print(dict.keys())
print(dict.values())

#Deleting a value
# 1.pop - student.pop("age")
# 2.del - del student["age"]

student={
   "name":"Aditya",
    "age":21,
    "Stu_id":28728238,
    "fathl":"sdd"
   }
del student["age"]
student.pop("age")
print(student.keys())
print(student.values())

#traversing a dictionary
# 1.for i in dict:
#     print(i,dict[i])
# 2. for key,value in dict.items():
student={
   "name":"Aditya",
    "age":21,
    "Stu_id":28728238,
    "fathl":"sdd"
   }
for i in student:
    print(i,student[i])
print(student.keys())
print(student.values())

#SET
#Set is a collection in which we store unique elements
#1.it is unordered,mutable and contain unique values
#2.does not indexing
#3.it initializes with curly braces

d={1,1,2,3,4,5}
print(d)
s={0,0,2,3}  #duplicate
print(s)
s={10,20,23,53} #unordered
print(s)
s={10,20,23,53} 
s.add(50)     #add a single value
s.update([2,3,4,5])   #add multiple values
print(s)
#1.remove()
#2.discard()
#3.

a={10,20,23,53} 
s={1,20}
# print(a.intersection(s))
# print(a.union(s))
print(a.difference(s))

