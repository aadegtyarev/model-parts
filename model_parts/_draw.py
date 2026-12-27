"""What the parts are drawn with."""
import build123d as bd


def block(x, y, z, at=(0, 0, 0)):
    """A block x by y by z: the centre of its base at the point at, up along z."""
    return bd.Pos(at[0], at[1], at[2] + z / 2) * bd.Box(x, y, z)


def rod(diameter, height, at=(0, 0, 0)):
    """A cylinder along z: the centre of its base at the point at, up along z."""
    return bd.Pos(at[0], at[1], at[2] + height / 2) * bd.Cylinder(diameter / 2, height)


def drilled(body, diameter, *points):
    """The body with holes right through along z."""
    for x, y in points:
        body -= rod(diameter, 200, (x, y, -100))
    return body


def corners(x, y):
    """The four corners of a rectangle x by y around zero."""
    return [(sx * x / 2, sy * y / 2) for sx in (1, -1) for sy in (1, -1)]
