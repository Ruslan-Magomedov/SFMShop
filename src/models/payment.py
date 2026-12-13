
class Payment:
    def __init__(self, amount: int|float):
        self.amount = amount

    def process_payment(self):
        raise NotImplemented("Метод должен быть переопределен")


class CardPayment(Payment):
    def __init__(self, amount: int|float, card: str):
        super().__init__(amount)
        self.__card = card

    def process_payment(self) -> str:
        return f"Оплата картой {self.__card[-4:]}: {self.amount} руб."


class PayPalPayment(Payment):
    def __init__(self, amount: int|float, email: str):
        super().__init__(amount)
        self._email = email

    def process_payment(self) -> str:
        return f"Оплата PayPal ({self._email}): {self.amount} руб."
