B5000 = 5000
B2000 = 2000
B1000 = 1000
B500 = 500
B200 = 200
B100 = 100


def withdraw_cash(amount):
    """
    Рассчитывает количество купюр каждого номинала для выдачи.
    Args:
        amount (int): сумма для снятия (кратная 100)
    Returns:
        dict: количество купюр каждого номинала
    """
    notes = {B5000: 0, B2000: 0, B1000: 0, B500: 0, B200: 0, B100: 0}

    for note in [B5000, B2000, B1000, B500, B200, B100]:
        notes[note] = amount // note
        amount %= note

    return notes


# Ввод суммы для снятия
withdrawal_amount = int(input("Введите сумму для снятия (кратную 100): "))

# Расчёт купюр
notes_count = withdraw_cash(withdrawal_amount)

# Вывод отчёта
print("\nОтчёт о выдаче наличных:")
for note, count in notes_count.items():
    if count > 0:
        print(f"{count} купюр по {note} руб.")
