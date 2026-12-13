

def load_orders_from_file(filename: str) -> list[str]:
    """Читает файл заказов построчно и возвращает список строк с данными."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            orders = [line.strip() for line in file if line.strip()]
            return orders
    except FileNotFoundError as err:
        print(f"Файл {filename} не найден\nошибка {err}")
        return []


def calculate_order_total(price: int | float, discount_rate: float) -> float:
    """Возвращает итоговую стоимость с учётом скидки, округлённую до 2 знаков."""
    return round(price * (1 - discount_rate), 2)


def get_discount_by_total(total: int | float) -> float:
    """Определяет размер скидки по сумме заказа (число от 0 до 1)."""
    if total <= 0:
        return 0
    elif total > 10_000:
        return 0.15
    elif total > 5000:
        return 0.1
    else:
        return 0.05


def process_orders(orders_data: list[str]) -> list[dict]:
    """Обрабатывает строки заказов и возвращает список словарей.    """
    list_orders  = []

    for i in orders_data:
        order_id, amount, status, user = i.split(":")
        amount = int(amount)
        discount = get_discount_by_total(amount)
        total_sum = calculate_order_total(amount, discount)
        list_orders.append({
            "order_id": order_id,
            "total": total_sum,
            "status": status,
            "user": user,
        })

    return list_orders


def analyze_orders(processed_orders: list[dict]) -> dict:
    """Собирает статистику по обработанным заказам и возвращает её словарём."""
    stats = {
        "total_orders": 0,
        "total_sum": 0,
        "by_status": {},
        "unique_users": set()
    }

    for order in processed_orders:
        stats["total_orders"] += 1
        stats["total_sum"] += order["total"]

        status = order["status"]
        stats["by_status"][status] = stats["by_status"].get(status, 0) + 1
        stats["unique_users"].add(order["user"])

    stats["unique_users"] = list(stats["unique_users"])
    return stats


def process_order_file(input_file: str, output_file: str):
    """Полный цикл: чтение файла, обработка заказов, статистика, запись отчёта."""
    data_list = load_orders_from_file(input_file)
    data_dict = process_orders(data_list)
    stats = analyze_orders(data_dict)

    status = ", ".join(f"{s}: {c}" for s, c in stats["by_status"].items())

    with open(output_file, "w", encoding="utf-8") as file:
        file.write(f"Обработано заказов: {stats['total_orders']}\n")
        file.write(f"Общая сумма: {stats['total_sum']} руб.\n")
        file.write(f"По статусам: {status}\n")
        file.write(f"Уникальных пользователей: {len(stats['unique_users'])}\n")
