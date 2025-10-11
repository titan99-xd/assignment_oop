import json
import os
from typing import Optional
from .client import Client
from .account import Account
from banking.client import Client
from banking.account import Account
from banking.exceptions import (
    AlreadyLoggedInException,
    NotLoggedInException,
    InvalidCredentialsException,
    UserAlreadyExistsException,
    AccountNotFoundException,
    InvalidAmountException,
    InsufficientFundsException,
    NotConnectedException,
)


class BankingSystem:
    """
    Main controller class for the banking system.

    Manages clients, accounts, and money transactions.
    Ensures singleton pattern with only one instance.
    """

    __instance = None

    def __new__(cls):
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)
        return cls.__instance

    def __init__(self):
        self.is_connected: bool = False
        self.logged_in_client: Optional[Client] = None
        self.clients: dict[str, Client] = {}
        self.data_file: str = "bank_data.json"

    """--- PRIVATE HELPERS ---"""

    def _check_connection(self) -> None:
        if not self.is_connected:
            raise NotConnectedException("Connect first.")

    def _check_login(self) -> None:
        self._check_connection()
        if self.logged_in_client is None:
            raise NotLoggedInException("Login first.")

    def _save_data(self) -> None:
        """Save client data to JSON file."""
        data = {username: client.to_dict()
                for username, client in self.clients.items()}
        with open(self.data_file, "w") as f:
            json.dump(data, f, indent=4)

    def _load_data(self) -> None:
        """Load client data from JSON file if exists."""
        if os.path.exists(self.data_file):
            with open(self.data_file, "r") as f:
                data = json.load(f)
                for client_data in data.get("clients", []):
                    client = Client.from_dict(client_data)
                    self.clients[client.username] = client

    """--- CONNECTION OPERATIONS ---"""

    def connect(self) -> None:
        """Connect to the banking system and load data."""
        if self.is_connected:
            print("Already connected.")
            return

        self.is_connected = True
        self._load_data()
        print("Connected successfully!")

    def disconnect(self) -> None:
        """Disconnect and save all data."""
        self._check_connection()
        self._save_data()
        self.is_connected = False
        self.logged_in_client = None
        print("Disconnected successfully!")

    """--- CLIENT OPERATIONS ---"""

    def register(self, username: str, password: str) -> None:
        """Register a new client."""
        self._check_connection()
        if self.logged_in_client is not None:
            raise AlreadyLoggedInException(
                "Logout first to register a new user.")
        if username in self.clients:
            raise UserAlreadyExistsException("User already exists.")

        self.clients[username] = Client(username, password)
        self._save_data()
        print(f"User '{username}' registered successfully!")

    def login(self, username: str, password: str) -> None:
        """Login a client."""
        self._check_connection()
        if self.logged_in_client is not None:
            raise AlreadyLoggedInException("Already logged in.")
        if username not in self.clients:
            raise InvalidCredentialsException("Invalid username or password.")
        client = self.clients[username]
        if not client.check_password(password):
            raise InvalidCredentialsException("Invalid username or password.")

        self.logged_in_client = client
        print(f"User '{username}' logged in successfully!")

    def logout(self) -> None:
        """Logout the current client."""
        self._check_connection()
        if self.logged_in_client is None:
            raise NotLoggedInException("Not logged in.")
        print(f"User '{self.logged_in_client.username}' logged out.")
        self.logged_in_client = None

    """--- ACCOUNT OPERATIONS ---"""

    def create_account(self, account_type: str = "checking", initial_balance: float = 0.0) -> None:
        """Create a new account for the logged-in client."""
        self._check_login()
        assert self.logged_in_client is not None  # for Pylance
        account = Account(account_type=account_type, balance=initial_balance)
        self.logged_in_client.add_account(account)
        self._save_data()
        print(f"Created {account_type} account with ID {account.account_id}.")

    def deposit(self, account_id: int, amount: float) -> None:
        """Deposit money into an account."""
        self._check_login()
        assert self.logged_in_client is not None
        account = self.logged_in_client.get_account(account_id)
        if account is None:
            raise AccountNotFoundException("Account not found.")
        account.deposit(amount)
        self._save_data()
        print(f"Deposited {amount} to account {account_id}.")

    def withdraw(self, account_id: int, amount: float) -> None:
        """Withdraw money from an account."""
        self._check_login()
        assert self.logged_in_client is not None
        account = self.logged_in_client.get_account(account_id)
        if account is None:
            raise AccountNotFoundException("Account not found.")
        account.withdraw(amount)
        self._save_data()
        print(f"Withdrew {amount} from account {account_id}.")

    def transfer(self, from_id: int, to_id: int, amount: float) -> None:
        """Transfer money between accounts of the logged-in client."""
        self._check_login()
        assert self.logged_in_client is not None
        from_acc = self.logged_in_client.get_account(from_id)
        if from_acc is None:
            raise AccountNotFoundException("Source account not found.")
        if amount > from_acc.balance:
            raise InsufficientFundsException("Insufficient balance.")

        # Find recipient account (any client)
        to_acc = None
        for client in self.clients.values():
            to_acc = client.get_account(to_id)
            if to_acc:
                break
        if to_acc is None:
            raise AccountNotFoundException("Target account not found.")

        from_acc.withdraw(amount)
        to_acc.deposit(amount)
        self._save_data()
        print(f"Transferred {amount} from {from_id} to {to_id}.")

    def list_all_clients(self) -> None:
        """Print all clients and their accounts."""
        self._check_connection()
        for client in self.clients.values():
            print(client)
            for account in client.accounts:
                print("  ", account)
