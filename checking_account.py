from main import Account

class Checking_Account(Account):
    def __init__(self,  owner_name, balance,overdraft_limit):
        super().__init__( owner_name, balance)
        self._overdraft_limit = overdraft_limit

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            self.record_transactions("deposit", amount)
            print(f"transaction Success - {amount} has been added to your account \n balance {self.get_balance}")
        else:
            print("Negative amount is not acceptable")

    def withdraw(self, amount):
        if amount < (self._balance + self._overdraft_limit):
            self._balance -= amount
            self.record_transactions("withdraw", amount)
            print(f"Transaction Success - {amount} has been deducted from your account\n balance: {self.get_balance}")
        else:
            print ("Transaction Not Possible- Overdraft Limit exceeded")