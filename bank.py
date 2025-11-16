from savings_account import SavingsAccount
from checking_account import Checking_Account

class Bank:

    def __init__(self, bank_name):
        self.bank_name = bank_name
        self.accounts = {}

    def create_account(self, account_type, owner_name, initial_deposit, **extra_params):
        if account_type == "savings":
            sv_account = SavingsAccount(owner_name,initial_deposit,extra_params)
            self.accounts[sv_account.account_number] = sv_account

            sv_account.display_account_info().



Azizi_bank = Bank("Azizi_bank")

Azizi_bank.create_account("savings","shershah",5500, interest_rate=5)
print(Azizi_bank.accounts)



