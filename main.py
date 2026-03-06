print("1-misol")
class Person:
    def __init__(self, name):
        self.__name=name

    def get_name(self):
        return self.__name

obj = Person("Vali")
print(obj.get_name())

print("2-misol")
class Student:
    def __init__(self,age):
        self.__age=age

    def set_age(self,age):
        self.__age=age

    def get_age(self):
        return self.__age

oj=Student(21)
print(oj.get_age())   
oj.set_age(26)
print(oj.get_age())

print("3-misol")
class User:
    def __init__(self,age):
        self.__age=age

    def get_age(self):
        return self.__age

    def setter(self):
        if self.__age>0:
            return f"Togri"
        else:
            return f"Notogri"

data=int(input("Yoshingizni kiriting: "))
user=User(data)
print(user.setter())





print("4-misol")
class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.__balance=balance
    def show_balance(self,password):
        if password=="123478":
            return f"salom Ali,\nSizning balansingiz: {self.__balance}"
        else:
            return f"uzur passwordni xato kiritdingiz!"
    
    def change_balance(self,password,amount):
        if password=="123478":
            if amount>=self.__balance:
                return f"kartada bunday summa mavjud emas"
            else:
                self.__balance=self.__balance-amount
                return f"{amount} so'm pul muvafaqiyatli yechildi! \nKartangizda qoldi {self.__balance}  so'm "
        else:
            return f"uzur passwordni xato kiritdingiz!"
bank=BankAccount("Ali",17000000)
print(bank.change_balance("123478",10000000))  

print("5-misol")
class Car:
    def __init__(self,model):
        self.__model=model

    def get_model(self):
        return self.__model

car=Car("BMW")
print(car.get_model())


print("6-misol")
class Account:
    def __init__(self,password):
        self.__password=password

    def check_password(self,pasport):
        return self.__password==pwd

akkaunt=Account("mrpassword")
print(akkaunt.check_password("mrpassword"))

print("10-misol")
class LoginSystem:
    def __init__(self, username, password):
        self.__username=username
        self.__password=password

    def login(self, u, p):
        if self.__username==u and self.__password==p:
            print("Salom Dunyo!")
        else:
            print("username yoki password xato")

sistema=LoginSystem("m.r44","2306")
print(sistema.login("m.r44","2306"))


























