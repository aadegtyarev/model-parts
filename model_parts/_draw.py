"""Чем рисуют детали."""
import build123d as bd


def block(x, y, z, at=(0, 0, 0)):
    """Брусок x × y × z: центр основания в точке at, вверх по z."""
    return bd.Pos(at[0], at[1], at[2] + z / 2) * bd.Box(x, y, z)


def rod(diameter, height, at=(0, 0, 0)):
    """Цилиндр вдоль z: центр основания в точке at, вверх по z."""
    return bd.Pos(at[0], at[1], at[2] + height / 2) * bd.Cylinder(diameter / 2, height)


def drilled(body, diameter, *points):
    """Тело с отверстиями насквозь вдоль z."""
    for x, y in points:
        body -= rod(diameter, 200, (x, y, -100))
    return body


def corners(x, y):
    """Четыре угла прямоугольника x × y вокруг нуля."""
    return [(sx * x / 2, sy * y / 2) for sx in (1, -1) for sy in (1, -1)]
