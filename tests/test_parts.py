import inspect
import unittest

import model_parts

LEVELS = ("[measured]", "[datasheet]", "[seller's drawing]", "[common module]", "[assumed]")
ARGUMENTS = {"xh_pair": (2,)}


def parts():
    for name in set(model_parts.__all__) - {"joints"}:
        module = getattr(model_parts, name)
        for part, function in inspect.getmembers(module, inspect.isfunction):
            if function.__module__ == module.__name__:
                yield part, function


class Parts(unittest.TestCase):
    def test_every_part_is_one_solid_and_says_where_its_sizes_are_from(self):
        for name, function in parts():
            with self.subTest(name):
                self.assertTrue(function.__doc__.startswith(LEVELS))
                body = function(*ARGUMENTS.get(name, ()))
                self.assertEqual(len(body.solids()), 1)
                self.assertTrue(body.is_valid)
                self.assertGreater(body.volume, 0)


if __name__ == "__main__":
    unittest.main()
