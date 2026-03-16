class MpesaAccount:
    def __init__(self,name,phone,balance):
        self.name=name
        self.phone=phone
        self.balance=balance
    def deposit(self,amount):
        self.balance +=amount
        print("Deposited",amount)
        print(f"Your Balance is {self.balance}")
    def withdraw(self,amount):
        if amount <= self.balance:
            self.balance -=amount
            print(f"withdrawn{amount}")
            print(f"New balance is {self.balance}")
        else:
            print("Insufficient balance")
    def check_balance(self):
        print(f"Balance is {self.balance}") 




user1=MpesaAccount("Stella",254703332232,6000)
user1.check_balance()
user1.deposit(7745)
user1.check_balance()
user1.withdraw(20000)

user2=MpesaAccount("John",254798453467,1000)
user2.check_balance()
user2.deposit(43555)
user2.check_balance()
user2.withdraw(2500)


user3=MpesaAccount("Alice",254748984323,500)
user3.check_balance()
user3.deposit(400)
user3.withdraw(1000)


user4=MpesaAccount("James",254790654372,6)
user4.check_balance()
user4.deposit(7000)
user4.withdraw(3000)

