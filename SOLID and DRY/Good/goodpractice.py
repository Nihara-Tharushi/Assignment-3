from abc import ABC, abstractmethod


class InsufficientFundsError(Exception):
    """Raised when withdrawal would violate account rules"""
    pass


class Account(ABC):
    """Base class for all account types"""
    
    def __init__(self, account_no: str, name: str, account_type: str, balance: float):
        self.account_no = account_no
        self.name = name
        self.account_type = account_type
        self.balance = balance
    
    def display(self):
        """Show account details"""
        print(f"\n{'='*40}")
        print(f"Account No: {self.account_no}")
        print(f"Name: {self.name}")
        print(f"Type: {self.account_type}")
        print(f"Balance: ${self.balance:.2f}")
        print(f"{'='*40}\n")
    
    @abstractmethod
    def withdraw(self, amount: float):
        """Withdraw money - implemented by subclasses"""
        pass
    
    def deposit(self, amount: float):
        """Deposit money"""
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.balance += amount


class SavingAccount(Account):
    """Saving account with minimum balance of $500"""
    
    MIN_BALANCE = 500.0
    
    def __init__(self, account_no: str, name: str, balance: float):
        if balance < self.MIN_BALANCE:
            raise ValueError(f"Initial balance must be >= ${self.MIN_BALANCE}")
        super().__init__(account_no, name, "SAVING", balance)
    
    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        
        if self.balance - amount < self.MIN_BALANCE:
            raise InsufficientFundsError(
                f"Cannot withdraw ${amount}. Minimum balance ${self.MIN_BALANCE} required. "
                f"Available: ${self.balance - self.MIN_BALANCE:.2f}"
            )
        
        self.balance -= amount
        print(f"Withdrew ${amount:.2f}")


class CurrentAccount(Account):
    """Current account with no minimum balance"""
    
    def __init__(self, account_no: str, name: str, balance: float):
        super().__init__(account_no, name, "CURRENT", balance)
    
    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        
        if amount > self.balance:
            raise InsufficientFundsError(
                f"Insufficient funds. Balance: ${self.balance:.2f}"
            )
        
        self.balance -= amount
        print(f"Withdrew ${amount:.2f}")


def create_account(account_no: str, name: str, acc_type: str, balance: float) -> Account:
    """Factory function to create accounts"""
    acc_type = acc_type.upper()
    
    if acc_type == "SAVING":
        return SavingAccount(account_no, name, balance)
    elif acc_type == "CURRENT":
        return CurrentAccount(account_no, name, balance)
    else:
        raise ValueError("Account type must be SAVING or CURRENT")


def get_input(prompt: str, input_type=str):
    """Get and validate user input"""
    while True:
        try:
            return input_type(input(prompt))
        except ValueError:
            print(f"Invalid input. Please enter a valid {input_type.__name__}.")


def main():
    """Main program"""
    print("\n=== Create Bank Account ===\n")
    
    # Get account details
    account_no = get_input("Enter Account Number: ")
    name = get_input("Enter Customer Name: ")
    acc_type = get_input("Enter Account Type (SAVING/CURRENT): ")
    balance = get_input("Enter Initial Balance: ", float)
    
    try:
        # Create account
        account = create_account(account_no, name, acc_type, balance)
        print("\n✓ Account created successfully!")
        account.display()
        
        # Perform withdrawal
        amount = get_input("Enter Amount to Withdraw: ", float)
        account.withdraw(amount)
        
        print(f"\n✓ New Balance: ${account.balance:.2f}")
        
    except (ValueError, InsufficientFundsError) as e:
        print(f"\n✗ Error: {e}")


if __name__ == "__main__":
    main()