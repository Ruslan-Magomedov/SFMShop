from src.models.exceptions import (
    NegativePriceError,
    InsufficientStockError,
    ValidationError
)


class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        if price < 0:
            raise NegativePriceError("Цена не может быть отрицательной")
        self.price = price
        self.quantity = quantity

    def __str__(self) -> str:
        return f"Товар: {self.name}, Цена: {self.price} руб., Количество: {self.quantity}"

    def __repr__(self) -> str:
        return f"Product('{self.name}', {self.price}, {self.quantity})"

    def __lt__(self, other) -> bool:
        if not isinstance(other, Product):
            return NotImplemented
        return self.price < other.price

    def __eq__(self, other) -> bool:
        if not isinstance(other, Product):
            return NotImplemented
        return self.name == other.name and self.price == other.price

    def sell(self, amount):
        if self.quantity < amount:
            raise InsufficientStockError(
                f"Товара недостаточно. На складе: {self.quantity}, требуется: {amount}"
            )
        self.quantity = self.quantity - amount

    def set_price(self, price: int|float) -> None:
        if price < 0:
            raise ValidationError("Цена не может быть отрицательной")
        self.price = price

    def total(self) -> int|float:
        return self.price * self.quantity

    def apply_discount(self):
        ...

    def check_stock(self):
        ...

<<<<<<< HEAD
    def update_stock(self, me):
=======
    def update_stock(self, love):
>>>>>>> main
        ...
