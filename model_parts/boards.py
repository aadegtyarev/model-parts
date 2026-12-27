"""Boards and modules. The long side along x, the centre of the board at zero, the
underside of the board at z = 0, components on top."""
from ._draw import block, corners, drilled, rod


def uno_q():
    """[datasheet] Arduino UNO Q, USB-C facing -x.

    Outline: datasheet ABX00162-ABX00173, section 12, the same for 2 and 4 GB. The
    places of the 3.2 mm holes are derived from its drawing: check them on a mock-up.
    The thickness of 1.0 and the lower connectors JMEDIA and JMISC: Arduino's "UNO Q
    simplified.stp". The top is one solid envelope of 10 mm (the JCTL pins), single
    connectors are not drawn. USB-C is taken from the drawing as a whole. The Qwiic
    socket at the +x edge faces outwards: its plug needs about 4.5 mm more.
    https://docs.arduino.cc/resources/datasheets/ABX00162-ABX00173-datasheet.pdf
    """
    board = (block(68.58, 53.34, 11)
             + block(0.7, 9.2, 3, (-34.64, 11.0, 1))         # USB-C
             + block(3.01, 38.5, 5.0, (-22.605, 0.01, -5))   # JMEDIA / JMISC
             + block(3.0, 38.5, 5.0, (24.26, 0.01, -5))
             + block(11.5, 13.0, 1.2, (12.74, -0.69, -1.2))
             + block(7.01, 7.01, 1.2, (9.675, -14.765, -1.2)))
    return drilled(board, 3.2, (-20.32, -24.13), (-19.05, 24.13), (31.75, -19.05), (31.75, 8.89))


def fe_urt_1():
    """[seller's drawing] Feetech FE-URT-1, the bus board for servos.

    55.8 x 38.4 x 16 with connectors, 3.1 mm holes at 48.5 x 28.7. The Feetech manual
    gives 55.8 x 36.6 x 11.5: the larger is taken. The 7 x 8 cut-outs at the holes for
    screw heads are assumed, the SCS ports are not drawn.
    https://evelta.com/content/datasheets/FE-URT-1-Manual.pdf
    """
    body = block(55.8, 38.4, 16)
    for x, y in corners(48.8, 30.8):
        body -= block(7, 8, 20, (x + (0.5 if x > 0 else -0.5), y, 1.6))
    return drilled(body, 3.1, *corners(48.5, 28.7))


def qwiic_hub():
    """[common module] Qwiic / STEMMA QT hub with 5 ports, a copy of Adafruit 5625.

    The original is 25.4 x 17.8 x 6, the size of the copy was worked out from a photo;
    here 26 x 18.5 x 6.5 with room to spare. The corner holes (20.3 x 12.7) are not
    drawn. The connectors face up: plugs need 12 mm above the board.
    """
    return block(26, 18.5, 6.5)


def tp5100():
    """[seller's drawing] TP5100 charging board: 25 x 17.2 x 8.

    The height is an estimate: board 1.6 and inductor 6.4. The components are assumed
    to stay 0.8 away from the long edges.
    """
    return block(25, 17.2, 1.6) + block(25, 15.6, 6.4, (0, 0, 1.6))


def bms_2s_10a():
    """[common module] BMS 2S 10 A (LB Group): 47.4 x 23.6 x 3.5 as offered."""
    return block(47.4, 23.6, 3.5)


def mini560_pro():
    """[seller's drawing] Mini560 PRO step-down converter: 33 x 18.

    The height of 9 is assumed: about 8 on a photo (the inductor).
    """
    return block(33, 18, 9)


def xl_10ah():
    """[common module] XL-10AH switch with a button: 36 x 16 x 6 with room to spare.

    The board is about 35 x 15 x 1.6 by a photo and one seller; the button is 9-10 mm
    from the VIN end (+-2 mm).
    """
    return block(36, 16, 6)


def ams1117_module():
    """[assumed] AMS1117 regulator mini module: 25 x 11 x 5, +-2 mm."""
    return block(25, 11, 5)


def max98357a():
    """[common module] MAX98357A amplifier, Adafruit 3006: 19.4 x 17.8 x 3.0.

    Other sellers have 20.3 x 17.8 x 2.5. The pins are not drawn.
    https://www.adafruit.com/products/3006
    """
    return block(19.4, 17.8, 3)


def gy_521():
    """[seller's drawing] GY-521 tilt sensor (MPU6050): 20.2 x 15.4.

    The height of 2.5 is assumed. Other sellers have boards up to 21 x 16. The two
    3.2 mm holes at the long side are not drawn: their pitch is unknown.
    """
    return block(20.2, 15.4, 2.5)


def inmp441_round():
    """[seller's drawing] INMP441 microphone on a round board, 14 mm across.

    The thickness of 3 is assumed: the board with the chip, without the pin header
    (about 11 with it). Sound enters from below (z = 0) through a hole in the centre:
    do not cover it. The notches at the sides are not drawn.
    """
    return rod(14, 3)


def ttp223_small():
    """[assumed] TTP223 touch sensor, the small board 15 x 11, +-1 mm.

    Board 1.6, components 12 x 9 x 2. The touch pad is underneath (z = 0).
    """
    return block(15, 11, 1.6) + block(12, 9, 2, (0, 0, 1.6))


def vl53l1x_black():
    """[seller's drawing] VL53L1X distance sensor on the black board with ears.

    25 x 12.5 (sellers write 10.7 and 12.2), two 3 mm holes 20 apart. The board of 1.6
    and the components of 13 x 9 x 2.5 around the sensor are assumed, +-2 mm. The size of
    the cap that comes with it is unknown: leave 4 mm in front of the sensor.
    """
    return drilled(block(25, 12.5, 1.6) + block(13, 9, 2.5, (0, 0, 1.6)), 3, (-10, 0), (10, 0))


def vl53l0x_black():
    """[seller's drawing] VL53L0X distance sensor on the black board: 25 x 12.5.

    Sellers write a width of 10.7 and 12.2, taken with room to spare. Two 3 mm holes 20
    apart. The total height of 4.5 is assumed.
    """
    return drilled(block(25, 12.5, 4.5), 3, (-10, 0), (10, 0))


def vl53l5cx_sparkfun():
    """[datasheet] VL53L5CX matrix distance sensor, SparkFun SEN-18642.

    From the Eagle file: 25.4 x 25.4 x 1.6, 3.3 mm holes on a square of 20.32, the sensor
    of 6.4 x 3.0 x 1.5 in the centre, two Qwiic sockets at the +-x edges. The plugs are
    not drawn.
    """
    board = block(25.4, 25.4, 1.6) + block(6.4, 3, 1.5, (0, 0, 1.6))
    for side in (1, -1):
        board += block(4.3, 6, 2.9, (side * 10.55, 0, 1.6))
    return drilled(board, 3.3, *corners(20.32, 20.32))


def gc9a01_round():
    """[seller's drawing] GC9A01 round display module, 1.28 inch: 45.5 x 38 x 3.2.

    The active area is 32.4 across. The places of the holes, the glass and the pin header
    are unknown; leave 10 mm beyond the side of 38 with the pins for the header and wires.
    """
    return block(45.5, 38, 3.2)


def ov5640_head():
    """[seller's drawing] OV5640 camera head on a flat cable: 8.5 x 8.5.

    The body of 4.6 and the lens of 6 mm across and 4.4 high are assumed; the lens faces up. The cable is
    not drawn. Catalogues give this size only for the 68 degree camera, the 120 degree
    one may differ: measure it.
    """
    return block(8.5, 8.5, 4.6) + rod(6, 4.4, (0, 0, 4.6))


def ov5640_usb():
    """[assumed] USB adapter of the OV5640 camera: 28 x 13 x 4, estimated from a photo."""
    return block(28, 13, 4)
