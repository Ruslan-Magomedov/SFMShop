from src.models.exceptions import ValidationError


class User:
    def __init__(self, name, email):
        self.name = name
        if "@" not in email:
            raise ValueError("Неверный формат email")
        self._email = email

    def get_info(self):
        return 'Пользователь: ' + self.name + ', Email: ' + self._email

    def set_email(self, email: str) -> None:
        if not "@" in email:
            raise ValidationError("Неверный формат email")
        self._email = email

    def get_email(self) -> str:
        return self._email
