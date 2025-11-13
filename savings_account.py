from main import Account

class SavingsAccount(Account):
    def __init__(self,account_number, owner_name, balance,):
        super().__init__(account_number,owner_name,balance)

    def deposit(self, amount):
        if amount > 0:
         self._balance += amount
         self.record_transactions("deposit", amount)
         print(f"transaction Success - {amount} has been added to your account \n balance {self._balance}")
        else:
           print("Negative amount is not acceptable")

    def withdraw(self, amount):
       if amount <= self._balance:
          self._balance -= amount
          self.record_transactions("withdraw", amount=amount)
       else:
          print("not enough")


sv_account = SavingsAccount(2323,"shersha",233)

sv_account.deposit(2500
                   )