USD_TO_RUB = 95.50  # Курс доллара к рублю

def convert_usd_to_rub(amount_usd):
    """
    Конвертирует сумму из долларов в рубли.
    Args:
        amount_usd (float): сумма в долларах
    Returns:
        float: сумма в рублях
    """
    return amount_usd * USD_TO_RUB

# Ввод суммы в долларах
usd_amount = float(input("Введите сумму в долларах: "))

# Конвертация и вывод результата
rub_amount = convert_usd_to_rub(usd_amount)
print(f"{usd_amount} USD = {rub_amount:,.2f} RUB")
