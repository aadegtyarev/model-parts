"""Power: batteries, protection, sockets."""
import build123d as bd

from ._draw import block, rod


def battery_2s1p():
    """[seller's drawing] SUYIJIA 2S1P battery pack: 67 x 37 x 20, lying.

    Wires and connector are not drawn. Leave room for the tolerance and for swelling.
    """
    return block(67, 37, 20)


def mf_r300(lead_mm=7.6):
    """[datasheet] Bourns MF-R300 resettable fuse.

    The largest size in the datasheet: 12.0 x 3.0 x 18.3; leads of 0.81 mm, pitch 5.1,
    down from z = 0, lead_mm long (not shorter than 7.6 by the datasheet).
    """
    body = block(12, 3, 18.3)
    for x in (-2.55, 2.55):
        body += rod(0.81, lead_mm + 1, (x, 0, -lead_mm))
    return body


def diode_do_201ad(lead_mm=3):
    """[datasheet] Diode in a DO-201AD case (1N5822): 5.3 across, 9.5 long, leads of 1.3 mm along z.

    In shrink tube about 6.5 across and 11 long. The centre of the case is at zero.
    """
    return rod(5.3, 9.5, (0, 0, -4.75)) + rod(1.3, 9.5 + 2 * lead_mm, (0, 0, -4.75 - lead_mm))


def dc_099(panel_mm=3):
    """[datasheet] Power socket 5.5 x 2.5 Kinghelm KH-DC-099 (LCSC C2847205).

    Axis z, outwards +z, the outer face of the panel at z = 0. The flange is 12.5 across
    and 2 thick, the thread M11 x 1 is 14.4 long, the tabs 9.7 (envelope 11 across); the
    washer, 14 across and 1.1 thick, and the nut, 14 across flats, stand behind a panel
    panel_mm thick.
    """
    nut = bd.extrude(bd.RegularPolygon(7, 6, major_radius=False), 2.5)
    return (rod(12.5, 2) + rod(11, 24.1, (0, 0, -24.1)) + rod(14, 1.1, (0, 0, -panel_mm - 1.1))
            + bd.Pos(0, 0, -panel_mm - 3.6) * nut)


def heatsink_20():
    """[seller's drawing] Heat sink 20 x 20 x 10, as a solid envelope.

    With adhesive tape and the tolerance leave 21 x 21 x 12.
    """
    return block(20, 20, 10)
