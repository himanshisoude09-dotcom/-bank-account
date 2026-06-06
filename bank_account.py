class BankAccount:
    """A simple bank account with PIN-protected withdrawals."""

    def __init__(self, name: str, balance: float, pin: str):
        self.name = name
        self.balance = balance
        self.pin = pin

    @property
    def pin(self):
        raise AttributeError("PIN cannot be accessed.")

    @pin.setter
    def pin(self, value: str):
        self._pin = value

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, amount: float):
        if amount < 0:
            raise ValueError("Balance cannot be negative.")
        self._balance = amount

    def __str__(self):
        return f"Account Holder: {self.name}\nBalance: ₹{self._balance:.2f}"

    def deposit(self, amount: float) -> str:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self._balance += amount
        return f"Deposited: ₹{amount:.2f} | New Balance: ₹{self._balance:.2f}"

    def withdraw(self, amount: float, pin: str) -> str:
        if pin != self._pin:
            raise PermissionError("Wrong PIN. Access denied.")
        if amount > self._balance:
            raise ValueError("Insufficient funds.")
        self._balance -= amount
        return f"Withdrawn: ₹{amount:.2f} | New Balance: ₹{self._balance:.2f}"