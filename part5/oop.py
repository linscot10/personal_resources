class BankAccount:
    def __init__(self,balance:float,owner:str):
        self.balance=balance
        self.owner=owner


def open_account(name:str):
    new_account=BankAccount(100,name)
    return new_account
Macau_account=open_account("Macau Reus")
print(Macau_account.balance)

def deposit_money(account:BankAccount,amount:int):
    account.balance+=amount
    
deposit_money(Macau_account,2000)
print(Macau_account.balance)
# Lawrence_Account=BankAccount(10000,"Osuru Lawrence")
# Paulas_Account=BankAccount(100,"Osuru Paulah")

# print(Lawrence_Account.balance)

# Lawrence_Account.balance =6500
# print(Lawrence_Account.balance)

# Lawrence_Account.balance+=3000
# print(Lawrence_Account.balance)
# print(Paulas_Account.balance)
        
# Lawrence_Account=BankAccount()
# Lawrence_Account.owner="Osuru Lawrence"
# Lawrence_Account.balance=0.39

# print(Lawrence_Account.owner)
# print(Lawrence_Account.balance)