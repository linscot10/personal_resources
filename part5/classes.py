class BankAccount:
    def __init__(self, account_number: str, owner: str, balance: float, annual_interest: float):
        self.account_number=account_number
        self.owner=owner
        self.balance=balance
        self.annual_interest=annual_interest
        
def manenos(owner:str):
    sesko =BankAccount("123456",owner,1000,100)
    return sesko
account__=manenos("Osuru Lawrence")
print(account__.balance)
Lawrence_account=BankAccount("123456","Osuru Lawrence",1000,100)
# print(Lawrence_account.owner)
# print(Lawrence_account.balance)
osuru_account={"account_number":"12345","owner":"Osuru Lawrence","balance":1000,"annual_interest":100}