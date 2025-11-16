from savings_account import SavingsAccount
from checking_account import Checking_Account

class Bank:

    def __init__(self, bank_name):
        self.bank_name = bank_name
        self.accounts = {}

    def create_account(self, account_type, owner_name, initial_deposit, **extra_params):
        if account_type == "savings":
            rate = extra_params.get("interest_rate")
            sv_account = SavingsAccount(owner_name, initial_deposit, rate)
            self.accounts[sv_account.account_number] = sv_account
            print("account creation successful, account has been added to bank system")
            sv_account.display_account_info()

        if account_type.lower() == "checking":
            limit = extra_params.get("overdraft_limit")
            ch_account = Checking_Account(owner_name, initial_deposit, limit)
            self.accounts[ch_account.account_number] =  ch_account
            print("account creation successful, account has been added to bank system")

    def find_account(self, account_number):
        search = self.accounts.get(account_number)
        if search != None:
            search.display_account_info()
            return search
        
    def transfer(self, from_account_number, to_account_number):
        pass


    def display_all_accounts(self):
        print("+============================================+")

        for item in self.accounts:
            self.accounts[item].display_account_info()
            print("+============================================+")


    



