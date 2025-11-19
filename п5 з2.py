def calculate_bmi(weight, height):
    """
    Рассчитывает индекс массы тела (ИМТ).
    Args:
        weight (float): вес в килограммах
        height (float): рост в метрах
    Returns:
        float: значение ИМТ
    """
    return weight / (height ** 2)

# Ввод данных (вес и рост в одной строке)
user_input = input("Введите вес (кг) и рост (м) через пробел: ")
weight, height = map(float, user_input.split())

# Расчёт ИМТ
bmi = calculate_bmi(weight, height)

# Вывод результата
print(f"Ваш ИМТ: {bmi:.1f}")
