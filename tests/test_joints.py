import unittest

from build123d import Box, Pos

from model_parts import joints

BLOCK = Box(60, 60, 60)


class Joints(unittest.TestCase):
    def fits(self, pair, block, gap, z):
        """One part, no clash, and exactly gap to the wall at the side (section at height z)."""
        self.assertEqual((len(pair.part.solids()), pair.part.is_valid), (1, True))
        rest = block - pair.cut
        self.assertAlmostEqual((pair.part & rest).volume if pair.part & rest else 0, 0, places=6)
        slab = Pos(0, 0, z) * Box(60, 60, 0.2)
        self.assertAlmostEqual((pair.part & slab).distance_to(rest & slab), gap, places=4)

    def test_every_pair_keeps_its_gap(self):
        up, down = Pos(0, 0, 30) * BLOCK, Pos(0, 0, -30) * BLOCK
        wall = Pos(0, 0, 1) * Box(60, 60, 2)
        self.fits(joints.pin(4, 6, gap=0.4), up, 0.4, 3)
        self.fits(joints.collar(40, 30, 4, 5, wall=2, gap=0.3), up, 0.3, 2)
        self.fits(joints.insert(20, 10, 2, 2, gap=0.25), down, 0.25, -1)
        self.fits(joints.button((8, 1.5), 4, (7, 1), wall=2, travel=0.8, gap=0.2), wall, 0.2, 1)
        self.fits(joints.hinge_pin(3, 20, gap=0.2), Pos(0, 0, 10) * Box(60, 60, 20), 0.2, 10)

    def test_a_button_can_be_put_in_and_then_stays(self):
        press = joints.button((8, 1.5), 4, (7, 1), wall=2, travel=0.8, gap=0.2)
        wall = Pos(0, 0, 1) * Box(60, 60, 2) - press.cut

        def meets(one, other, up=0.0):
            common = Pos(0, 0, up) * one & other
            return bool(common) and common.volume > 1e-6
        self.assertFalse(any(meets(press.part, wall, up) for up in (0, 0.5, 1, 2, 3)))  # from outside
        self.assertFalse(any(meets(press.flange, press.part, up) for up in (0, -0.5, -1)))  # from inside
        self.assertTrue(meets(press.flange, wall, 0.1))  # the ring keeps it in
        self.assertFalse(meets(press.part, wall, -0.8))  # the travel
        self.assertTrue(meets(press.part, wall, -0.9))

    def test_a_screw_boss(self):
        one = joints.screw_boss(3, head=(6.5, 1))
        self.assertAlmostEqual(one.screw_mm, 8)  # 2 of the cover under the head and 6 of thread
        body = one.boss - one.pilot
        self.assertEqual(len(body.solids()), 1)
        box = body.bounding_box()
        self.assertAlmostEqual(box.min.Z, -8)
        self.assertAlmostEqual(box.max.Z, 0)
        cover = Pos(0, 0, 1.5) * Box(20, 20, 3) - one.through
        self.assertAlmostEqual(cover.bounding_box().size.Z, 3)

    def test_what_would_not_work_is_refused(self):
        for make in (lambda: joints.button((4, 1), 4, (7, 1), wall=2, travel=1, gap=0.2),
                     lambda: joints.hinge_pin(3, 20, gap=0.2, head=(3.3, 1)),
                     lambda: joints.screw_boss(3, pilot=3.2),
                     lambda: joints.screw_boss(1, head=(6, 1)),
                     lambda: joints.collar(40, 30, 2, 5, wall=2, gap=0.3),
                     lambda: joints.insert(20, 10, 2, 2, gap=0.2, proud=2),
                     lambda: joints.pin(4, 6, gap=-0.1),
                     lambda: joints.pin(0, 6, gap=0.4),
                     lambda: joints.pin(4, 0, gap=0.4),
                     lambda: joints.button((8, 1), 0, (7, 1), wall=2, travel=1, gap=0.2),
                     lambda: joints.button((8, 1), 4, (7, 0), wall=2, travel=1, gap=0.2),
                     lambda: joints.hinge_pin(3, 20, gap=0.2, head=(6, 0)),
                     lambda: joints.collar(40, 30, 4, -5, wall=2, gap=0.3),
                     lambda: joints.insert(20, 10, 0, 2, gap=0.25),
                     lambda: joints.screw_boss(3, pilot=0),
                     lambda: joints.screw_boss(3, bottom=-2),
                     lambda: joints.screw_boss(3, grip=0)):
            with self.assertRaises(ValueError):
                make()


if __name__ == "__main__":
    unittest.main()
