import math

def calculate_rectangle_area(width, height):
    """
    Рассчитывает площадь прямоугольника.
    Args:
        width (float): ширина прямоугольника
        height (float): высота прямоугольника
    Returns:
        float: площадь прямоугольника
    """
    return width * height

def calculate_circle_area(radius):
    """
    Рассчитывает площадь круга.
    Args:
        radius (float): радиус круга
    Returns:
        float: площадь круга
    """
    return math.pi * (radius ** 2)

# Расчёт площади прямоугольника
print("Расчёт площади прямоугольника:")
rect_width = float(input("Введите ширину прямоугольника: "))
rect_height = float(input("Введите высоту прямоугольника: "))
rect_area = calculate_rectangle_area(rect_width, rect_height)
print(f"Площадь прямоугольника: {rect_area:.2f}")

# Расчёт площади круга
print("\nРасчёт площади круга:")
circle_radius = float(input("Введите радиус круга: "))
circle_area = calculate_circle_area(circle_radius)
print(f"Площадь круга: {circle_area:.2f}")
