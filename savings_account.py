from main import Account

class SavingsAccount(Account):
    def __init__(self, owner_name, balance,interest_rate):
        super().__init__(owner_name,balance)
        self.interest_rate = interest_rate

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
          print("Balance not enough")

    def apply_interest(self):
       interest = self._balance * (self.interest_rate/100)
       self._balance += interest


