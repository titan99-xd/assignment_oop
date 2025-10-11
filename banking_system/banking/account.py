from typing import Optional
from banking.exceptions import InvalidAmountException, InsufficientFundsException


class Account:
    _id_counter = 100

    def __init__(self, account_type: str = "checking", balance: float = 0.0, account_id: Optional[int] = None):
        """
        Initialize a new account.

        :param account_type: Type of account (checking/savings)
        :param balance: Initial balance (converted to float)
        :param account_id: Optional ID; auto-generated if None
        """
        # Assign account_id
        if account_id is None:
            self.__account_id = Account._id_counter
            Account._id_counter += 1
        else:
            self.__account_id = account_id
            if account_id >= Account._id_counter:
                Account._id_counter = account_id + 1

        self.account_type = account_type

        # Ensure balance is a float
        try:
            self.__balance: float = float(balance)
        except ValueError as exc:
            raise InvalidAmountException("Balance must be a number.") from exc

        if self.__balance < 0:
            raise InvalidAmountException("Balance cannot be negative.")

    @property
    def account_id(self) -> int:
        return self.__account_id

    @property
    def balance(self) -> float:
        return self.__balance

    def deposit(self, amount: float) -> float:
        """
        Deposit money into the account.
        """
        if amount <= 0:
            raise InvalidAmountException("Deposit amount must be positive.")
        self.__balance += amount
        return self.__balance

    def withdraw(self, amount: float) -> float:
        """
        Withdraw money from the account.
        """
        if amount <= 0:
            raise InvalidAmountException("Withdrawal amount must be positive.")
        if amount > self.__balance:
            raise InsufficientFundsException("Insufficient balance.")
        self.__balance -= amount
        return self.__balance

    def to_dict(self) -> dict:
        """
        Serialize the account as a dictionary.
        """
        return {
            "account_id": self.__account_id,
            "account_type": self.account_type,
            "balance": self.__balance
        }

    @staticmethod
    def from_dict(data: dict) -> "Account":
        """
        Create an Account instance from a dictionary.
        """
        try:
            return Account(
                account_type=data["account_type"],
                balance=float(data["balance"]),
                account_id=int(data["account_id"])
            )
        except (KeyError, ValueError) as exc:
            raise InvalidAmountException("Invalid account data.") from exc

    def __str__(self) -> str:
        return f"Account({self.__account_id}, {self.account_type}, {self.__balance:.2f})"
