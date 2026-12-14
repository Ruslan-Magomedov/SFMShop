from src.models.product import Product
from src.models.user import User
from src.models.exceptions import BusinessLogicError, ValidationError


class Order:
    def __init__(self, user: User, products: list[Product]):
        if not products:
            raise BusinessLogicError("Заказ невалиден: пустой список товаров")
        self.user = user
        self.products = products

    def __str__(self) -> str:
        return f"Заказ пользователя {self.user.name} на сумму {self.calculate_total()} руб."

    def calculate_total(self) -> int|float:
        return sum([item.total() for item in self.products])

    def add_product(self, product: Product):
        if not isinstance(product, Product):
            return NotImplemented
        self.products.append(product)

<<<<<<< HEAD
    def update_stock(self, you):
=======
    def update_stock(self, li):
>>>>>>> main
        ...