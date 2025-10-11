"""Class represents a bank client
    They have username password for login, personal information and multiple accounts
"""

from .account import Account


class Client:
    # Initialize a new client
    def __init__(self, username, password):
        self.__username = username
        self.__password = password
        self.__accounts = []

    # Encapsulated Properties
    @property
    def username(self):
        return self.__username

    @property
    def password(self):
        return self.__password

    @property
    def accounts(self):
        return self.__accounts

    # Account Management
    def add_account(self, account):
        """Add a new account to the client."""
        self.__accounts.append(account)

    def get_account(self, account_id):
        """Find account by ID."""
        for acc in self.__accounts:
            if acc.to_dict()['account_id'] == account_id:
                return acc
        return None

    # Return client data as a dictionary for saving to file
    def to_dict(self):
        return {
            'username': self.__username,
            'password': self.__password,
            'accounts': [acc.to_dict() for acc in self.__accounts]
        }

    @staticmethod
    def from_dict(data):
        client = Client(data['username'], data['password'])
        for acc_data in data['accounts']:
            client.add_account(Account.from_dict(acc_data))
        return client

    # String representation of account with format
    def __str__(self):
        return f"Client({self.__username}, Accounts: {len(self.__accounts)})"
