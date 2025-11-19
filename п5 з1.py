TAX_RATE = 0.13  # Налоговая ставка 13%

def calculate_tax(income):
    """
    Рассчитывает подоходный налог и доход после вычета налога.
    Args:
        income (float): годовой доход пользователя
    Returns:
        tuple: (сумма налога, доход после вычета налога)
    """
    tax = income * TAX_RATE
    income_after_tax = income - tax
    return tax, income_after_tax

# Ввод данных
annual_income = float(input("Введите годовой доход: "))

# Расчёт налога и дохода после вычета
tax_amount, net_income = calculate_tax(annual_income)

# Вывод результатов с форматированием
print(f"Общая сумма дохода: {annual_income:,.2f} руб.")
print(f"Сумма рассчитанного налога: {tax_amount:,.2f} руб.")
print(f"Сумма «на руки» после вычета налога: {net_income:,.2f} руб.")
