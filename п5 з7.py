# Калькулятор расчёта затрат на поездку на такси

PRICE_PER_LITER = 49.5   # руб./литр — константа


def get_user_input():
    """
    Функция для получения входных данных от пользователя.
    Разделяет логику ввода от расчётов — улучшает переиспользуемость кода.
    Возвращает кортеж (расстояние, расход топлива).
    """
    try:
        # Запрашиваем у пользователя расстояние поездки
        distance = float(input("Введите расстояние поездки (км): "))
        # Запрашиваем расход топлива (л на 100 км)
        fuel_consumption = float(input("Введите расход топлива (л на 100 км): "))
        return distance, fuel_consumption
    except ValueError:
        # Обработка ошибки, если пользователь ввёл не число
        print("Ошибка: введите числовые значения.")
        return None, None


def calculate_fuel_consumption(distance, fuel_consumption):
    """
    Рассчитывает общий расход топлива для поездки.
    Формула: (расстояние / 100) * расход на 100 км.
    Аргументы:
        distance (float) — расстояние в км;
        fuel_consumption (float) — расход топлива (л/100 км).
    Возвращает:
        float — общий расход топлива в литрах.
    """
    return (distance / 100) * fuel_consumption


def calculate_total_cost(fuel_amount, price_per_liter):
    """
    Рассчитывает стоимость топлива для поездки.
    Аргументы:
        fuel_amount (float) — объём топлива в литрах;
        price_per_liter (float) — цена за литр топлива.
    Возвращает:
        float — общая стоимость топлива.
    """
    return fuel_amount * price_per_liter


def display_results(fuel_amount, total_cost):
    """
    Формирует и выводит результаты расчёта пользователю.
    Аргументы:
        fuel_amount (float) — объём топлива в литрах;
        total_cost (float) — стоимость топлива в рублях.
    """
    print(f"\nРезультаты расчёта:")
    print(f"Необходимый объём топлива: {fuel_amount:.2f} литров")
    print(f"Стоимость топлива: {total_cost:.2f} руб.")


def main():
    """
    Основная функция программы — «точка входа».
    Объединяет все шаги: ввод → расчёт → вывод.
    """
    # Шаг 1: получаем данные от пользователя
    distance, fuel_consumption = get_user_input()

    # Проверяем, были ли ошибки при вводе (возвращены None)
    if distance is None or fuel_consumption is None:
        return  # завершаем программу при ошибке ввода

    # Шаг 2: рассчитываем расход топлива
    fuel_amount = calculate_fuel_consumption(distance, fuel_consumption)

    # Шаг 3: рассчитываем общую стоимость
    total_cost = calculate_total_cost(fuel_amount, PRICE_PER_LITER)

    # Шаг 4: выводим результаты
    display_results(fuel_amount, total_cost)


# Запуск программы (выполняется только если файл запущен напрямую, а не импортирован)
if __name__ == "__main__":
    main()
