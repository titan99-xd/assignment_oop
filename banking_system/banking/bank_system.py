"""Main file for managing clients and their accounts"""

import json
import os
from .client import Client
from .account import Account

from .exceptions import *


class BankingSystem:
    """Main controller class for the banking system."""

    # Class variable to store the single instance (Singleton Pattern)
    __instance = None

    """
    Singleton Pattern implementation.

    This ensures only ONE Bank instance ever exists.
    If instance exists, return it. Otherwise, create new one.
    """

    def __new__(cls):
        if cls.__instance is None:
            cls.__instance = super(BankingSystem, cls).__new__(cls)
        return cls.__instance

    def __init__(self):
        self.__connected = False
        self.__logged_in_client = None
        self.__clients = {}
        self.__data_file = "bank_data.json"

    @property
    def is_connected(self):
        return self.__connected

    @property
    def current_client(self):
        return self.__logged_in_client

    """--- PRIVATE HELPERS ---"""

    def __check_connection(self):
        if not self.__connected:
            raise NotConnectedException("Connect first.")

    def __check_login(self):
        self.__check_connection()
        if not self.__logged_in_client:
            raise NotLoggedInException("Login first.")

    def __save_data(self):
        """Save client data to JSON file."""
        data = {
            username: client.to_dict()
            for username, client in self.__clients.items()
        }
        with open(self.__data_file, "w") as f:
            json.dump(data, f, indent=4)

    """--- OPERATIONS ---"""
    # Connect and Disconnect

    def connect(self):
        if self.__connected:
            print("Already connected.")
            return

        print("Connecting to banking system...")

        if os.path.exists(self.__data_file):
            with open(self.__data_file, 'r') as f:
                data = json.load(f)
                self.__clients = {
                    username: Client.from_dict(info)
                    for username, info in data.items()
                }
        else:
            # Seed with one default client
            admin = Client("Miraj", "miraj123")
            self.__clients["admin"] = admin
            self.__save_data()

        self.__connected = True
        print("Connected successfully!")

    def disconnect(self):
        # Save all data and disconnect.
        self.__check_connection()
        self.__save_data()
        self.__connected = False
        self.__logged_in_client = None
        print("Disconnected successfully!")

    """--- CLIENT OPERATIONS ---"""

    # Register a new user (only allowed when logged out).
    def register(self, username, password):
        self.__check_connection()
        if self.__logged_in_client:
            raise AlreadyLoggedInException(
                "Logout first to register a new user.")
        if username in self.__clients:
            raise UserAlreadyExistsException("User already exists.")

        new_client = Client(username, password)
        self.__clients[username] = new_client
        self.__save_data()
        print(f"User '{username}' registered successfully!")

    # Login for the user in the system
    def login(self, username, password):
        self.__check_connection()
        if self.__logged_in_client:
            raise AlreadyLoggedInException("Already logged in.")
        if username not in self.__clients or self.__clients[username].password != password:
            raise InvalidCredentialsException("Invalid username or password.")
        self.__logged_in_client = self.__clients[username]
        print(f"User '{username}' logged in successfully!")

    # Logout for the user
    def logout(self):
        self.__check_connection()
        if not self.__logged_in_client:
            raise NotLoggedInException("Not logged in.")
        print(f"User '{self.__logged_in_client.username}' logged out.")
        self.__logged_in_client = None

    """--- ACCOUNT OPERATIONS ---"""

    "CRUD OPERATIONS"
    # Create Account for the client

    def create_account(self, account_type="checking", initial_balance=0):
        self.__check_login()
        client = self.__logged_in_client
        new_id = len(client.accounts) + 100
        account = Account(new_id, account_type, initial_balance)
        client.add_account(account)
        self.__save_data()
        print(f"New {account_type} account created with ID {new_id}.")

    # Read all Data
    def list_all_clients(self):
        self.__check_connection()
        print("\n--- CLIENTS AND ACCOUNTS ---")
        for client in self.__clients.values():
            print(client)
            for acc in client.accounts:
                print("  ", acc)
        print("--------------------------\n")

    # Update the account details
    def update_account(self, account_id, account_type=None, balance=None):
        self.__check_login()
        account = self.__logged_in_client.get_account(account_id)
        if not account:
            raise AccountNotFoundException("Account not found.")

        if account_type:
            account.account_type = account_type
        if balance is not None:
            if balance < 0:
                raise InvalidAmountException("Balance cannot be negative.")
            account._Account__balance = balance

        self.__save_data()
        print(f"Account {account_id} updated successfully!")

    # Delete Account
    def delete_account(self, account_id):
        self.__check_login()
        client = self.__logged_in_client
        account = client.get_account(account_id)
        if not account:
            raise AccountNotFoundException("Account not found.")

        client.accounts.remove(account)
        self.__save_data()
        print(f"Account {account_id} deleted successfully!")

    """Money Transactions"""

    # Deposit money in the account
    def deposit(self, account_id, amount):
        self.__check_login()
        if amount <= 0:
            raise InvalidAmountException("Deposit must be positive.")
        account = self.__logged_in_client.get_account(account_id)
        if not account:
            raise AccountNotFoundException("Account not found.")
        account.deposit(amount)
        self.__save_data()
        print(f"Deposited {amount}€ to account {account_id}.")

    # Withdraw Money from the account
    def withdraw(self, account_id, amount):
        self.__check_login()
        if amount <= 0:
            raise InvalidAmountException("Withdrawal must be positive.")
        account = self.__logged_in_client.get_account(account_id)
        if not account:
            raise AccountNotFoundException("Account not found.")
        if amount > account.get_balance():
            raise InsufficientFundsException("Insufficient balance.")
        account.withdraw(amount)
        self.__save_data()
        print(f"Withdrew {amount}€ from account {account_id}.")

    # Transfer money between accounts
    def transfer(self, from_id, to_id, amount):
        self.__check_login()
        if amount <= 0:
            raise InvalidAmountException("Transfer must be positive.")
        from_acc = self.__logged_in_client.get_account(from_id)
        if not from_acc:
            raise AccountNotFoundException("Source account not found.")
        if amount > from_acc.get_balance():
            raise InsufficientFundsException("Insufficient funds.")

        # Find recipient account (any client)
        to_acc = None
        for client in self.__clients.values():
            to_acc = client.get_account(to_id)
            if to_acc:
                break
        if not to_acc:
            raise AccountNotFoundException("Target account not found.")
        from_acc.withdraw(amount)
        to_acc.deposit(amount)
        self.__save_data()
        print(f"Transferred {amount}€ from {from_id} to {to_id}.")
