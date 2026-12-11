# Question 1: Bank Account Management System

class Bank_Account:
    def __init__ (self,account_holder,balance=0):
        self.account_holder=account_holder
        self.balance=balance

    def deposit(self):
        global balance
        self.amount= float(input("ENTER DEPOSIT AMOUNT: "))
        
        if self.amount>=0:
            self.balance+=self.amount
            print("AMOUNT DEPOSITED SUCCESSFULLY!!!")

        else:
            print("DEPOSITED AMOUNT MUST BE GRATER THAN 0 !!!")

    def withdraw(self):
        global balance
        self.amount= float(input("ENTER WITHDRAW AMOUNT: "))

        if self.amount<=self.balance:
            self.balance-=self.amount
            print("AMOUNT WITHDRAWED SUCCESSFULLY!!!")

        else:
            print("INSUFFICENT BALANCE !!!")

    def display(self):
        global balance
        print (f"ACCOUNT HOLDER NAME: {self.account_holder}\nACCOUNT BALANCE: {self.balance}")

costomer_name= input("ENTER ACCOUNT HOLDER NAME: ").upper()
account= Bank_Account(costomer_name)
while True:
    print("1. DEPOSIT")
    print("2. WITHDRAW")
    print("3. DISPLAY ACCOUNT HOLDER NAME AND BALANCE")
    print("4. EXIT")

    choice= int(input("ENTER YOUR CHOICE: "))

    if choice==1:
        account.deposit()

    elif choice==2:
        account.withdraw()

    elif choice==3:
         account.display()

    elif choice==4:
        print("THANK YOU FOR USING BANK ACCOUNT MANAGEMENT SYSTEM !!!")
        break

    else:
        print("INVALID CHOICE !!!")



