"""Joints of printed parts in pairs: both halves are built from the same sizes.

A function returns the part and the cut for it. The gap on a side (`gap`) is yours: in a
project with agent3d take no less than `required_mm` from the answer of `check`. Axis z, the
seam at z = 0. A joint is put in its place by the same shift for all its bodies:

    peg = pin(4, 6, gap=0.65)
    lid = lid + Pos(10, 10, 5) * peg.part
    box = box - Pos(10, 10, 5) * peg.cut

No joint has been printed yet: print a test piece before you trust the sizes.

After interface_recipes.py of Amagine3D (https://github.com/amagine-ai/Amagine3D,
Copyright 2026 amagine-ai, Apache License 2.0, text in licenses/); rewritten shorter, the conditions changed.
"""
from typing import Any, NamedTuple

from build123d import Align, Cylinder, Pos, RectangleRounded, extrude

OVER = 1.0
"""a cut goes beyond the part by so much, not to leave a film"""


class Pair(NamedTuple):
    part: Any
    """what to add to one part or print by itself"""
    cut: Any
    """what to subtract from the other"""


class Button(NamedTuple):
    part: Any
    """the cap with the stem: goes in from outside"""
    flange: Any
    """the ring put on the stem from inside and glued"""
    cut: Any
    """the hole: subtract from the wall"""


class ScrewBoss(NamedTuple):
    boss: Any
    """the boss: add to the housing"""
    pilot: Any
    """the blind hole for the thread: subtract from the housing together with the boss"""
    through: Any
    """the passage of the screw: subtract from the cover"""
    screw_mm: float
    """the greatest length of the screw under its head: take the next shorter one on sale"""


def _need(true, why):
    if not true:
        raise ValueError(why)


def _rod(diameter, low, high):
    _need(diameter > 0 and high > low, "diameters and lengths must be above zero")
    return Pos(0, 0, low) * Cylinder(diameter / 2, high - low,
                                     align=(Align.CENTER, Align.CENTER, Align.MIN))


def _slab(width, depth, radius, low, high):
    _need(high > low and 0 < 2 * radius < min(width, depth),
          "sizes must be above zero, the radius above zero and below half a side")
    return Pos(0, 0, low) * extrude(RectangleRounded(width, depth, radius), amount=high - low)


def pin(diameter, length, *, gap, end_gap=0.5):
    """A pin up from z = 0 and a blind socket, deeper than the pin by end_gap."""
    _need(min(gap, end_gap) >= 0, "the gap must not be below zero")
    return Pair(_rod(diameter, 0, length), _rod(diameter + 2 * gap, -OVER, length + end_gap))


def collar(width, depth, radius, height, *, wall, gap, end_gap=0.5):
    """The hollow collar of a lid and the socket for it. Sizes are outside the collar."""
    _need(min(gap, end_gap) >= 0, "the gap must not be below zero")
    _need(0 < wall < radius, "the corner radius must exceed the wall, or the corner inside is sharp")
    ring = _slab(width, depth, radius, 0, height) - _slab(
        width - 2 * wall, depth - 2 * wall, radius - wall, -OVER, height + OVER)
    return Pair(ring, _slab(width + 2 * gap, depth + 2 * gap, radius + gap,
                            -OVER, height + end_gap))


def insert(width, depth, radius, thickness, *, gap, end_gap=0.0, proud=0.0):
    """An insert (window, cover plate) and the pocket for it.

    The face of the pocket is z = 0, the floor below; proud: how far the insert stands out.
    """
    _need(min(gap, end_gap) >= 0, "the gap must not be below zero")
    _need(proud < thickness, "the insert is all outside: proud must be below the thickness")
    floor = proud - thickness
    return Pair(_slab(width, depth, radius, floor, proud),
                _slab(width + 2 * gap, depth + 2 * gap, radius + gap, floor - end_gap, OVER))


def button(cap, stem, flange, *, wall, travel, gap, glue_gap=0.1):
    """A button that does not fall out: a cap with a stem, a ring to glue on and the hole in the wall.

    cap and flange are (diameter, thickness), stem is a diameter. The wall is from z = 0 to
    wall, the cap above; the button is drawn released: the ring rests against the wall from
    below. Pressed, it goes down by travel. glue_gap is the gap on a side for glue between
    stem and ring. Print it with the cap on the bed.
    """
    hole = stem + 2 * gap
    _need(min(gap, glue_gap) >= 0 and travel > 0, "gaps must not be below zero, travel must be above zero")
    _need(min(cap[0], flange[0]) > hole, "cap and ring must be wider than the hole, or the button falls out")
    top = wall + travel
    return Button(_rod(stem, -flange[1], top) + _rod(cap[0], top, top + cap[1]),
                  _rod(flange[0], -flange[1], 0) - _rod(stem + 2 * glue_gap, -flange[1] - OVER, OVER),
                  _rod(hole, -OVER, wall + OVER))


def hinge_pin(diameter, span, *, gap, end_gap=0.3, head=None):
    """The pin of a hinge and one hole for all its knuckles. head is (diameter, thickness).

    The knuckles take z from 0 to span; the pin, head on top, is shorter by end_gap below.
    Nothing keeps the pin from leaving upwards: cover the head with a neighbour or glue it.
    """
    head = head or (1.7 * diameter, 1.2)
    _need(gap >= 0 and 0 <= end_gap < span, "gaps must not be below zero, nor the pin shorter than zero")
    _need(head[0] > diameter + 2 * gap, "the head must be wider than the hole, or the pin falls through")
    return Pair(_rod(diameter, end_gap, span) + _rod(head[0], span, span + head[1]),
                _rod(diameter + 2 * gap, -OVER, span + OVER))


def screw_boss(cover, *, screw=3.0, through=3.4, pilot=2.6, boss=7.5, grip=6.0, tip=0.8,
               bottom=1.2, head=None):
    """A boss for a self-tapping screw into plastic and the passage in the cover.

    The seam is at z = 0: a cover of thickness cover above, the boss below. grip is the thread
    in the boss, tip the space under the end of the screw, bottom the floor of the boss. head
    is (diameter, depth) of the countersink for the head. The default sizes are for M3 and
    assumed by us without a source: the hole is fitted to the screw and the plastic. For
    another screw give all four: screw, through, pilot, boss.
    """
    _need(pilot < screw < through < boss, "pilot < screw < through < boss is needed")
    _need(grip > 0 and min(tip, bottom) >= 0, "grip must be above zero, tip and bottom not below zero")
    _need(boss - pilot >= screw, "the wall of the boss is thinner than half the screw")
    sunk = head[1] if head else 0.0
    _need(0 <= sunk < cover, "no cover is left under the head")
    hole = _rod(through, -OVER, cover + OVER)
    if head:
        _need(head[0] > through, "the countersink must be wider than the passage")
        hole += _rod(head[0], cover - sunk, cover + OVER)
    deep = grip + tip
    return ScrewBoss(_rod(boss, -deep - bottom, 0), _rod(pilot, -deep, OVER), hole,
                     cover - sunk + grip)
