"""Drives and sound."""
from ._draw import block, rod


def hd_1910():
    """[seller's drawing] Feetech HD-1910-C001 (HD1910M) servo: 34 x 20 x 23.

    The axis of the shaft, z, passes through zero, the middle of the thickness is z = 0.
    The discs, 16 across, stand out by 3 at both ends. The connectors, 8 x 15 x 5, are on
    the +y face: their place is assumed, +-4 mm. Holes not drawn: 4 of 1.6 mm in the ends
    (30 x 16) and 8 of 1.6 mm in the discs on a circle of 12. Tolerance +-0.2.
    https://cdn.shopify.com/s/files/1/0673/6848/5000/files/FEETECH-HD-1910-C001-Drawing.pdf
    """
    return (block(34, 20, 23, (7.5, 0, -11.5)) + rod(16, 29, (0, 0, -14.5))
            + block(8, 5, 15, (8.5, 12.5, -7.5)))


def speaker_2809():
    """[common module] Speaker 28 x 9 x 3.9.

    The thickness is from Soberton SP-2809, Taoglas SPKM.289 has 3.5. The ears are not drawn.
    """
    return block(28, 9, 3.9)
