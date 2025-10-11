class BankingException(Exception):
    """Base exception for all banking-related errors."""


class NotConnectedException(BankingException):
    """Raised when trying to perform an operation without connecting to the system."""


class AlreadyLoggedInException(BankingException):
    """Raised when trying to log in while a client is already logged in."""


class NotLoggedInException(BankingException):
    """Raised when trying to perform actions that require login without being logged in."""


class InvalidCredentialsException(BankingException):
    """Raised when username or password provided is incorrect."""


class UserAlreadyExistsException(BankingException):
    """Raised when attempting to register a username that already exists."""


class InsufficientFundsException(BankingException):
    """Raised when attempting to withdraw or transfer more funds than available in the account."""


class AccountNotFoundException(BankingException):
    """Raised when the specified account ID does not exist."""


class InvalidAmountException(BankingException):
    """Raised when a monetary amount is negative, zero, or otherwise invalid."""
