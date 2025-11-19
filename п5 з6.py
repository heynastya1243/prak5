def calculate_distance(x1, y1, x2, y2):
    """
    Вычисляет евклидово расстояние между двумя точками.
    Args:
        x1, y1 (float): координаты первой точки
        x2, y2 (float): координаты второй точки
    Returns:
        float: расстояние между точками
    """
    return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

def calculate_triangle_area(a, b, c):
    """
    Вычисляет площадь треугольника по формуле Герона.
    Args:
        a, b, c (float): длины сторон треугольника
    Returns:
        float: площадь треугольника
    """
    p = (a + b + c) / 2  # полупериметр
    area = (p * (p - a) * (p - b) * (p - c)) ** 0.5
    return area

# Ввод координат трёх точек
print("Введите координаты точки A (x y):")
x_a, y_a = map(float, input().split())
print("Введите координаты точки B (x y):")
x_b, y_b = map(float, input().split())
print("Введите координаты точки C (x y):")
x_c, y_c = map(float, input().split())

# Расчёт длин сторон
side_ab = calculate_distance(x_a, y_a, x_b, y_b)
side_bc = calculate_distance(x_b, y_b, x_c, y_c)
side_ca = calculate_distance(x_c, y_c, x_a, y_a)

# Расчёт площади треугольника
triangle_area = calculate_triangle_area(side_ab, side_bc, side_ca)

# Вывод результата
print(f"Площадь треугольника: {triangle_area:.2f}")
