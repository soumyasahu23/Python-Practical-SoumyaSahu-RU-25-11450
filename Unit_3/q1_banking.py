# Name: Soumya Sahu
# Roll Number: RU-25-11450
# Unit: 3
# Question Number: 3.1
# Title: Multi-Account Banking Application


class BankAccount:
    total_accounts = 0       # class variable
    interest_rate = 3.5      # class variable (percent per annum)
    OVERDRAFT_LIMIT = 0      # no overdraft: balance can never go negative

    def __init__(self, account_number, holder, opening_balance=0.0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Invalid account number (must be 10 digits).")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number   # protected
        self.holder = holder
        self.__balance = float(opening_balance)  # private
        self.history = []
        BankAccount.total_accounts += 1
        self.history.append(f"Account opened with {opening_balance:.2f}")

    # ---- accessors ----
    @property
    def account_number(self):
        return self._account_number

    @property
    def balance(self):
        return self.__balance

    # ---- operations ----
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self.history.append(f"Deposited {amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance + BankAccount.OVERDRAFT_LIMIT:
            raise ValueError("Insufficient funds (overdraft protection).")
        self.__balance -= amount
        self.history.append(f"Withdrew {amount:.2f}")

    def transfer(self, other, amount):
        if other is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount)
        other.deposit(amount)
        self.history[-1] = f"Transferred {amount:.2f} to {other.account_number}"
        other.history[-1] = f"Received {amount:.2f} from {self.account_number}"

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100
        self.__balance += interest
        self.history.append(f"Interest credited {interest:.2f}")

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(number):
        return isinstance(number, str) and number.isdigit() and len(number) == 10

    def __str__(self):
        return f"[{self.account_number}] {self.holder:<12} Balance: {self.__balance:,.2f}"


accounts = {}


def get_account(prompt):
    num = input(prompt).strip()
    if num not in accounts:
        print("  Account not found.")
        return None
    return accounts[num]


def get_amount(prompt="  Amount: "):
    try:
        return float(input(prompt))
    except ValueError:
        raise ValueError("Amount must be a number.")


def main():
    while True:
        print("\n===== Bank Menu =====")
        print("1. Create account   2. Deposit    3. Withdraw")
        print("4. Transfer         5. Show details / history")
        print("6. List all         7. Set interest rate")
        print("8. Credit interest  9. Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                num = input("  10-digit account number: ").strip()
                holder = input("  Holder name: ").strip()
                bal = get_amount("  Opening balance: ")
                if num in accounts:
                    raise ValueError("Account number already exists.")
                accounts[num] = BankAccount(num, holder, bal)
                print("  Account created.")
            elif ch == "2":
                acc = get_account("  Account no: ")
                if acc:
                    acc.deposit(get_amount())
                    print("  Done.", acc)
            elif ch == "3":
                acc = get_account("  Account no: ")
                if acc:
                    acc.withdraw(get_amount())
                    print("  Done.", acc)
            elif ch == "4":
                src = get_account("  From account: ")
                dst = get_account("  To account: ")
                if src and dst:
                    src.transfer(dst, get_amount())
                    print("  Transfer complete.\n ", src, "\n ", dst)
            elif ch == "5":
                acc = get_account("  Account no: ")
                if acc:
                    print(" ", acc)
                    for h in acc.history:
                        print("   -", h)
            elif ch == "6":
                for acc in accounts.values():
                    print(" ", acc)
                print(f"  Total accounts: {BankAccount.total_accounts}, "
                      f"Interest rate: {BankAccount.interest_rate}%")
            elif ch == "7":
                BankAccount.set_interest_rate(get_amount("  New rate (%): "))
                print("  Rate updated to", BankAccount.interest_rate)
            elif ch == "8":
                for acc in accounts.values():
                    acc.add_interest()
                print("  Interest credited to all accounts.")
            elif ch == "9":
                print("Goodbye!")
                break
            else:
                print("  Invalid choice.")
        except ValueError as e:
            print("  Error:", e)


if __name__ == "__main__":
    main()
