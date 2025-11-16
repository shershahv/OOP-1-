from abc import ABC, abstractmethod
import uuid
class Account(ABC):
    
    def __init__(self, owner_name, balance):
        self._account_number = str(uuid.uuid1())
        self._owner_name = owner_name
        self._balance = balance
        self._transactions =[]

        

    @abstractmethod
    def deposit(self,amount):
        pass

    @abstractmethod
    def withdraw(self,amount):
        pass


    def get_balance(self):
        return self._balance
    
    def record_transactions(self,description, amount):
        self._transactions.append({
            "description": description,
            "amount": amount,
            "balance_after": self._balance
        })


    def display_account_info(self):
        """Display basic account details."""
        print(f"Account Number: {self._account_number}")
        print(f"Owner: {self._owner_name}")
        print(f"Balance: ${self._balance:.2f}")

    @property
    def account_number(self):
        return self._account_number