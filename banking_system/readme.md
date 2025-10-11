## Check below for how to use the system

-
-

# Banking System Package

A modular Python banking system for managing clients, accounts, and transactions with persistent JSON storage.  
Supports multi-account clients, secure password handling, CRUD operations, and basic banking transactions.

---

## **Features**

- Client management:
  - Register new users
  - Login/logout
  - Multiple accounts per client
- Account management:
  - Checking and savings accounts
  - Create, read, update, delete (CRUD) operations
  - Unique account IDs
- Transactions:
  - Deposit and withdraw
  - Transfer between accounts (including across clients)
- Secure password storage with SHA-256 hashing
- Persistent data using JSON files
- Error handling via custom exceptions
- Singleton design pattern for `BankingSystem`

---

## **Folder Structure**

banking_system/
│
├── banking/ <-- Python package
│ ├── init.py
│ ├── account.py
│ ├── client.py
│ ├── bank_system.py
│ └── exceptions.py
│
├── demo.py <-- Script to test/run the package
├── requirements.txt <-- Optional, for dependencies
└── README.md <-- Project documentation

---

## **Installation**

Clone the repository:

```bash
git clone <https://github.com/titan99-xd/assignment_oop>
cd banking_system


# Example usage of the banking system:

from banking.bank_system import BankingSystem

# Initialize banking system
bank = BankingSystem()
bank.connect()

# Register a new client
bank.register("alice", "password123")

# Login as the client
bank.login("alice", "password123")

# Create accounts
bank.create_account(account_type="checking", initial_balance=500)
bank.create_account(account_type="savings", initial_balance=1000)

# Deposit and Withdraw
bank.deposit(account_id=100, amount=200)
bank.withdraw(account_id=100, amount=50)

# Transfer money between accounts
bank.transfer(from_id=100, to_id=101, amount=150)

# List all clients and accounts
bank.list_all_clients()

# Logout and disconnect
bank.logout()
bank.disconnect()
```

------>Exceptions<------

All exceptions inherit from BankingException.

->NotConnectedException: Raised if system not connected.

->AlreadyLoggedInException: Raised if trying to login/register while logged in.

->NotLoggedInException: Raised if client not logged in.

->InvalidCredentialsException: Wrong username/password.

->UserAlreadyExistsException: Registering existing user.

->InsufficientFundsException: Withdraw/transfer exceeds balance.

->AccountNotFoundException: Account ID does not exist.

->InvalidAmountException: Amount ≤ 0.

<Classes Overview-->

# Account:

Represents a bank account with account_id, account_type, and balance.

Methods: deposit(), withdraw(), to_dict(), from_dict()

# Client:

->Represents a client with username, hashed password, and multiple accounts.

Methods: check_password(), add_account(), get_account(), to_dict(), from_dict()

# BankingSystem:

->Singleton controller for managing clients and accounts.

->Handles connection, client operations, account operations, and transactions.

# Exceptions:

->Custom exceptions for error handling in banking operations.

# Product Ownership

This product is the intellectual property of **Abhinav Gautam**.

All rights reserved.
