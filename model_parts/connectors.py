"""Connectors as mated pairs. Wires along x, the centre of the base at zero."""
from ._draw import block

_XH_PAIR = {2: (11.9, 7.6, 7.0), 3: (16, 11, 7), 4: (15, 12, 7), 8: (16, 26, 7)}


def xt30_pair():
    """[common module] A pair of Amass XT30U: 26.6 x 10.5 x 5.5.

    The pair itself is about 20.1 x 10.2 x 5.2, the rest is a little room and 3 mm of
    straight 16 AWG wire at each end.
    """
    return block(26.6, 10.5, 5.5)


def xh_pair(pins):
    """[assumed] A pair of JST XH on wires, 2, 3, 4 or 8 contacts, with room to spare.

    With 2 contacts the wires leaving by 2.75 mm are counted in.
    """
    return block(*_XH_PAIR[pins])


def scs_port():
    """[assumed] A 5264 servo port with its mating half: 6 x 10 x 5.6."""
    return block(6, 10, 5.6)


def usb_c_plug():
    """[assumed] A USB-C plug on a cable: 15 x 14 x 11, with room to spare."""
    return block(15, 14, 11)


def socket_2x30():
    """[common module] Socket 2 x 30, pitch 1.27 (for JMISC of the UNO Q): 40 x 5.5 x 4.6 with room to spare.

    The body is about 38.1 x 3.4-4.5 x 4.3-4.6. The solder tails (about 3 mm) are not
    drawn: with the bend of the wires about 15 mm is needed under the board.
    """
    return block(40, 5.5, 4.6)
