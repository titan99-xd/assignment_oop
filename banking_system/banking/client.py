from typing import List, Optional
from banking.account import Account


class Client:
    """
    Represents a bank client.

    Attributes:
        username (str): Unique username for the client.
        accounts (List[Account]): List of accounts owned by the client.
    """

    def __init__(self, username: str, password: str):
        """
        Initialize a new client.

        :param username: Client's username
        :param password: Client's password (plain text)
        """
        self.__username: str = username
        self.__password: str = password
        self.__accounts: List[Account] = []

    @property
    def username(self) -> str:
        return self.__username

    @property
    def accounts(self) -> List[Account]:
        return self.__accounts

    def check_password(self, password: str) -> bool:
        """
        Check if the provided password matches the client's password.

        :param password: Password to verify
        :return: True if correct, False otherwise
        """
        return self.__password == password

    def add_account(self, account: Account) -> None:
        """
        Add a new account to the client.

        :param account: Account object to add
        """
        self.__accounts.append(account)

    def get_account(self, account_id: int) -> Optional[Account]:
        """
        Retrieve an account by ID.

        :param account_id: ID of the account
        :return: Account object if found, else None
        """
        for acc in self.__accounts:
            if acc.account_id == account_id:
                return acc
        return None

    def to_dict(self) -> dict:
        """
        Serialize the client to a dictionary.

        :return: Dictionary representation of the client
        """
        return {
            "username": self.__username,
            "password": self.__password,
            "accounts": [acc.to_dict() for acc in self.__accounts]
        }

    @staticmethod
    def from_dict(data: dict) -> "Client":
        """
        Create a Client object from a dictionary.

        :param data: Dictionary containing client data
        :return: Client instance
        """
        client = Client(data["username"], data["password"])
        for acc_data in data.get("accounts", []):
            client.add_account(Account.from_dict(acc_data))
        return client

    def __str__(self) -> str:
        return f"Client({self.__username}, Accounts: {len(self.__accounts)})"
