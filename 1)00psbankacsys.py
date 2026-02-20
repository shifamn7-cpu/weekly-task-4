#)BANK ACCOUNT SYSTEM
class BankAccount:
    def __init__(self,name,ac_number,ac_balance):
        self.name=name
        self.ac_number=ac_number
        self.ac_balance=ac_balance
    def deposit(self,amount):
        if amount>0:
            self.ac_balance+=amount
            print(f"deposited:{amount}")
        else:
            print("deposit amount should be positive")
    def withdraw(self,amount):
        if amount>0:
            if amount<=self.ac_balance:
                self.ac_balance-=amount
                print(f"Withdraw amount:{amount}")
            else:
                print("insufficient balance.")
        else:
            print("Withdrawal Amount must be positive.")
    def display_balance(self):
        print("-Account Detils-")
        print("Account Holder:",self.name)
        print("Account Number:",self.ac_number)
        print("Account Balance:",self.ac_balance)
p1=BankAccount("shifa mn",10776,130000)
#p1.display_balance()
p1.deposit(12000)
p1.withdraw(3000)
p1.display_balance()


    