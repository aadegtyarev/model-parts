"""Bought parts for 3D models in build123d.

The description of every part begins with how far its sizes can be trusted:

[measured] a bought part was measured;
[datasheet] a drawing or datasheet of the maker;
[seller's drawing] a picture from the page of a seller;
[common module] a size from a catalogue or an offer, other sellers may differ by 1-2 mm;
[assumed] no source, the size is taken with room to spare or from a photo.

Joints of printed parts (pin, hinge, screw boss) are in joints: these are not
bought parts, you set the sizes.
"""
from . import actuators, boards, connectors, joints, power

__all__ = ["actuators", "boards", "connectors", "joints", "power"]
