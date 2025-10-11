from banking.bank_system import BankingSystem
from banking.exceptions import *


def main():
    # Initialize the banking system
    bank = BankingSystem()

    # Connect to the system (loads JSON or creates default admin)
    bank.connect()

    try:
        # Register a new client
        bank.register("alice", "password123")
    except UserAlreadyExistsException:
        print("User 'alice' already exists. Skipping registration.")

    try:
        # Login as Alice
        bank.login("alice", "password123")
    except InvalidCredentialsException:
        print("Invalid credentials. Cannot login.")
        return
    except AlreadyLoggedInException:
        print("Already logged in.")

    # Create two accounts for Alice
    bank.create_account(account_type="checking", initial_balance=500)
    bank.create_account(account_type="savings", initial_balance=1000)

    # Deposit money
    try:
        bank.deposit(account_id=100, amount=200)
    except (AccountNotFoundException, InvalidAmountException) as e:
        print(f"Deposit failed: {e}")

    # Withdraw money
    try:
        bank.withdraw(account_id=100, amount=50)
    except (AccountNotFoundException, InvalidAmountException, InsufficientFundsException) as e:
        print(f"Withdrawal failed: {e}")

    # Transfer money between accounts
    try:
        bank.transfer(from_id=100, to_id=101, amount=150)
    except (AccountNotFoundException, InvalidAmountException, InsufficientFundsException) as e:
        print(f"Transfer failed: {e}")

    # List all clients and accounts
    bank.list_all_clients()

    # Logout
    bank.logout()

    # Disconnect the banking system (saves data)
    bank.disconnect()


if __name__ == "__main__":
    main()
