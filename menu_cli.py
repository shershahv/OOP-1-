from bank import Bank

def main():
    bank = Bank("My Bank")

    while True:
        print("\n==== BANK MENU ====")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. View Account Info")
        print("5. View All Accounts")
        print("6. Exit")

        choice = input("Choose an option: ")

        # -------------------------------------------
        # 1. CREATE ACCOUNT
        # -------------------------------------------
        if choice == "1":
            print("\n-- Create Account --")
            owner = input("Enter owner name: ")
            acc_type = input("Account type (savings/checking): ").lower()
            initial = float(input("Initial deposit: "))

            if acc_type == "savings":
                rate = float(input("Enter interest rate: "))
                bank.create_account("savings", owner, initial, interest_rate=rate)

            elif acc_type == "checking":
                limit = float(input("Enter overdraft limit: "))
                bank.create_account("checking", owner, initial, overdraft_limit=limit)

            else:
                print("Invalid account type!")

        # -------------------------------------------
        # 2. DEPOSIT
        # -------------------------------------------
        elif choice == "2":
            print("\n-- Deposit Money --")
            acc_number = input("Enter account number: ")
            acc = bank.find_account(acc_number)

            if acc:
                amount = float(input("Enter deposit amount: "))
                acc.deposit(amount)

        # -------------------------------------------
        # 3. WITHDRAW
        # -------------------------------------------
        elif choice == "3":
            print("\n-- Withdraw Money --")
            acc_number = input("Enter account number: ")
            acc = bank.find_account(acc_number)

            if acc:
                amount = float(input("Enter withdrawal amount: "))
                acc.withdraw(amount)

        # -------------------------------------------
        # 4. VIEW ACCOUNT INFO
        # -------------------------------------------
        elif choice == "4":
            print("\n-- View Account Info --")
            acc_number = input("Enter account number: ")
            bank.find_account(acc_number)

        # -------------------------------------------
        # 5. VIEW ALL ACCOUNTS
        # -------------------------------------------
        elif choice == "5":
            print("\n-- All Accounts --")
            bank.display_all_accounts()

        # -------------------------------------------
        # 6. EXIT
        # -------------------------------------------
        elif choice == "6":
            print("Exiting... Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
