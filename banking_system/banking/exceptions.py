class BankingException(Exception):
    pass


class NotConnectedException(BankingException):
    pass


class AlreadyLoggedInException(BankingException):
    pass


class NotLoggedInException(BankingException):
    pass


class InvalidCredentialsException(BankingException):
    pass


class UserAlreadyExistsException(BankingException):
    pass


class InsufficientFundsException(BankingException):
    pass


class AccountNotFoundException(BankingException):
    pass


class InvalidAmountException(BankingException):
    pass
