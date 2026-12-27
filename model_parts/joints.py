"""Парные соединения печатных деталей: обе половины строятся из одних размеров.

Функция возвращает деталь и вырез под неё. Зазор на сторону (`gap`) задаёте вы: в
проекте с agent3d берите не меньше `required_mm` из ответа `check`. Ось z, стык в z = 0.
Соединение ставят на место одним и тем же сдвигом для всех тел:

    peg = pin(4, 6, gap=0.65)
    lid = lid + Pos(10, 10, 5) * peg.part
    box = box - Pos(10, 10, 5) * peg.cut

Ни одно соединение пока не напечатано: распечатайте пробу, прежде чем верить размерам.

По мотивам interface_recipes.py из Amagine3D (https://github.com/amagine-ai/Amagine3D,
Copyright 2026 amagine-ai, Apache License 2.0, текст в licenses/); переписано короче, условия изменены.
"""
from typing import Any, NamedTuple

from build123d import Align, Cylinder, Pos, RectangleRounded, extrude

OVER = 1.0
"""вырез выходит за деталь на столько, чтобы не оставить плёнку"""


class Pair(NamedTuple):
    part: Any
    """что прибавить к одной детали или напечатать отдельно"""
    cut: Any
    """что вычесть из другой"""


class Button(NamedTuple):
    part: Any
    """шляпка со стержнем: вставляют снаружи"""
    flange: Any
    """кольцо, которое надевают на стержень изнутри и приклеивают"""
    cut: Any
    """отверстие: вычесть из стенки"""


class ScrewBoss(NamedTuple):
    boss: Any
    """стойка: прибавить к корпусу"""
    pilot: Any
    """глухое отверстие под резьбу: вычесть из корпуса вместе со стойкой"""
    through: Any
    """проход винта: вычесть из крышки"""
    screw_mm: float
    """наибольшая длина винта под головкой: берите ближайшую меньшую из продажи"""


def _need(true, why):
    if not true:
        raise ValueError(why)


def _rod(diameter, low, high):
    _need(diameter > 0 and high > low, "диаметры и длины больше нуля")
    return Pos(0, 0, low) * Cylinder(diameter / 2, high - low,
                                     align=(Align.CENTER, Align.CENTER, Align.MIN))


def _slab(width, depth, radius, low, high):
    _need(high > low and 0 < 2 * radius < min(width, depth),
          "размеры больше нуля, радиус больше нуля и меньше половины стороны")
    return Pos(0, 0, low) * extrude(RectangleRounded(width, depth, radius), amount=high - low)


def pin(diameter, length, *, gap, end_gap=0.5):
    """Штифт вверх от z = 0 и глухое гнездо, глубже штифта на end_gap."""
    _need(min(gap, end_gap) >= 0, "зазор не меньше нуля")
    return Pair(_rod(diameter, 0, length), _rod(diameter + 2 * gap, -OVER, length + end_gap))


def collar(width, depth, radius, height, *, wall, gap, end_gap=0.5):
    """Бортик крышки, полый, и гнездо под него. Размеры — снаружи бортика."""
    _need(min(gap, end_gap) >= 0, "зазор не меньше нуля")
    _need(0 < wall < radius, "радиус угла больше стенки, иначе внутри острый угол")
    ring = _slab(width, depth, radius, 0, height) - _slab(
        width - 2 * wall, depth - 2 * wall, radius - wall, -OVER, height + OVER)
    return Pair(ring, _slab(width + 2 * gap, depth + 2 * gap, radius + gap,
                            -OVER, height + end_gap))


def insert(width, depth, radius, thickness, *, gap, end_gap=0.0, proud=0.0):
    """Вкладыш (окно, накладка) и карман под него.

    Поверхность кармана — z = 0, дно ниже; proud — на сколько вкладыш выступает.
    """
    _need(min(gap, end_gap) >= 0, "зазор не меньше нуля")
    _need(proud < thickness, "вкладыш весь снаружи: proud меньше толщины")
    floor = proud - thickness
    return Pair(_slab(width, depth, radius, floor, proud),
                _slab(width + 2 * gap, depth + 2 * gap, radius + gap, floor - end_gap, OVER))


def button(cap, stem, flange, *, wall, travel, gap, glue_gap=0.1):
    """Кнопка, которая не выпадает: шляпка со стержнем, кольцо на клей и отверстие в стенке.

    cap и flange — (Ø, толщина), stem — Ø. Стенка от z = 0 до wall, шляпка сверху; кнопка
    нарисована отпущенной: кольцо упёрто в стенку снизу. Нажатая уходит вниз на travel.
    glue_gap — зазор на сторону под клей между стержнем и кольцом. Печатают шляпкой на стол.
    """
    hole = stem + 2 * gap
    _need(min(gap, glue_gap) >= 0 and travel > 0, "зазоры не меньше нуля, ход больше нуля")
    _need(min(cap[0], flange[0]) > hole, "шляпка и кольцо шире отверстия, иначе кнопка выпадет")
    top = wall + travel
    return Button(_rod(stem, -flange[1], top) + _rod(cap[0], top, top + cap[1]),
                  _rod(flange[0], -flange[1], 0) - _rod(stem + 2 * glue_gap, -flange[1] - OVER, OVER),
                  _rod(hole, -OVER, wall + OVER))


def hinge_pin(diameter, span, *, gap, end_gap=0.3, head=None):
    """Ось петли и одно отверстие на все проушины. head — (Ø, толщина) шляпки.

    Проушины занимают z от 0 до span; ось с шляпкой сверху короче их на end_gap снизу.
    От выпадения вверх ось ничто не держит: закройте шляпку соседней деталью или приклейте.
    """
    head = head or (1.7 * diameter, 1.2)
    _need(gap >= 0 and 0 <= end_gap < span, "зазоры не меньше нуля, ось не короче нуля")
    _need(head[0] > diameter + 2 * gap, "шляпка шире отверстия, иначе ось провалится")
    return Pair(_rod(diameter, end_gap, span) + _rod(head[0], span, span + head[1]),
                _rod(diameter + 2 * gap, -OVER, span + OVER))


def screw_boss(cover, *, screw=3.0, through=3.4, pilot=2.6, boss=7.5, grip=6.0, tip=0.8,
               bottom=1.2, head=None):
    """Стойка под саморез по пластику и проход в крышке.

    Стык в z = 0: крышка толщиной cover сверху, стойка вниз. grip — резьба в стойке, tip —
    пустота под концом винта, bottom — дно стойки. head — (Ø, глубина) утопления головки.
    Размеры по умолчанию — для M3, приняты нами без источника: отверстие подбирают под винт
    и пластик. Для другого винта задайте все четыре: screw, through, pilot, boss.
    """
    _need(pilot < screw < through < boss, "нужно pilot < screw < through < boss")
    _need(grip > 0 and min(tip, bottom) >= 0, "резьба больше нуля, tip и bottom не меньше нуля")
    _need(boss - pilot >= screw, "стенка стойки тоньше половины винта")
    sunk = head[1] if head else 0.0
    _need(0 <= sunk < cover, "под головкой не осталось крышки")
    hole = _rod(through, -OVER, cover + OVER)
    if head:
        _need(head[0] > through, "утопление шире прохода")
        hole += _rod(head[0], cover - sunk, cover + OVER)
    deep = grip + tip
    return ScrewBoss(_rod(boss, -deep - bottom, 0), _rod(pilot, -deep, OVER), hole,
                     cover - sunk + grip)
