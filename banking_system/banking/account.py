from .exceptions import InvalidAmountException, InsufficientFundsException


class Account:
    """Represents a bank account with unique ID, type, and balance."""

    _id_counter = 100  # Class-level counter for unique account IDs

    def __init__(self, account_type: str = "checking", balance: float = 0.0, account_id: int = None):
        if account_id is None:
            self.__account_id = Account._id_counter
            Account._id_counter += 1
        else:
            self.__account_id = account_id
            if account_id >= Account._id_counter:
                Account._id_counter = account_id + 1

        self.account_type = account_type
        if balance < 0:
            raise InvalidAmountException("Initial balance cannot be negative.")
        self.__balance = balance

    @property
    def account_id(self) -> int:
        return self.__account_id

    @property
    def balance(self) -> float:
        return self.__balance

    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise InvalidAmountException("Deposit amount must be positive.")
        self.__balance += amount
        return self.__balance

    def withdraw(self, amount: float) -> float:
        if amount <= 0:
            raise InvalidAmountException("Withdrawal amount must be positive.")
        if amount > self.__balance:
            raise InsufficientFundsException("Insufficient balance.")
        self.__balance -= amount
        return self.__balance

    def to_dict(self) -> dict:
        return {
            "account_id": self.__account_id,
            "account_type": self.account_type,
            "balance": self.__balance
        }

    @staticmethod
    def from_dict(data: dict):
        return Account(
            account_type=data["account_type"],
            balance=data["balance"],
            account_id=data["account_id"]
        )

    def __str__(self):
        return f"Account({self.__account_id}, {self.account_type}, {self.__balance:.2f})"
