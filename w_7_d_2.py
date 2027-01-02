#class and objects
class student:
    pass
s1=student()
s1.name="jsksj"
s1.age=21
s1.studentid=29358
s1.fathername="sada"
s2=student()
s2.name="dghv"
s2.age=22
s2.fathername="dada"
s1.studentid=5426
print(s1.name)
print(s2.name)

# class student:
#     def__init__(self,name,age,studentid,fathername):
#         print("Student")
# s1=student()
# s1.name="jsksj"
# s1.age=21
# s1.studentid=29358
# s1.fathername="sada"
# s2=student()
# s2.name="dghv"
# s2.age=22
# s2.fathername="dada"
# s1.studentid=5426
# print(s1.name)
# print(s2.name)

# class student:
#     def __init__(self,name,age,studentid,fathername):
        # self.name=name
        # self.age=age
        # print("Student")
        # self.studentid=studentid
        # self.fathername=fathername
# s1=student("Aditya",21,37727,"sgds")
# print(s1.name)

# class car:
#     def __init__(self,max_speed,model,brand,no_of_seat):
#         self.max_speed=max_speed
#         self.model=model
#         self.brand=brand
#         self.no_of_seat=no_of_seat
#         print("Car")
#     def start(self):
#         print("Car starts")
#     def stop(self):
#         print("Car stops")
#     def accelerate(self):
#         print("Accelerate")
# c1=car("audi",220,"sfyw",4)
# print(c1.max_speed)
# print(c1.model)
# print(c1.brand)
# print(c1.no_of_seat)
# c1.stop()


class bank:
    def __init__(self,account_holder_name,account_balance,account_number):
        self.account_holder_name=account_holder_name
        self.account_balance=account_balance
        self.account_number=account_number
        print("Bank")
    def withdraw_money(self,amount):
        if amount<=account_balance:
            account_balance-=amount
            print(amount,"withdraw successfully") 
        else:
            print("insufficient balance")
    def deposit(self,amount):
        account_balance+=amount
        print("money deposited")
    def current_balance_show(self):
        print(account_balance)
b1=bank("Sanvi",2000,34567)
print(b1.account_holder_name)
print(b1.account_balance)
print(b1.account_number)
b1.deposit()
b1.withdraw_money()
b1.current_balance_show()