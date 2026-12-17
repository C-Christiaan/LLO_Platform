import unittest

from Backend.database.leerstijl import bouw_leerstijl_positie


def onderdelen(x=5, y=2):
    return [
        {"naam": "Pragmatisme", "cijfer": x},
        {"naam": "Orde & structuur", "cijfer": y},
    ]


class LeerstijlPositieTests(unittest.TestCase):
    def test_analysis_scores_place_marker_in_correct_grid_cell(self):
        positie = bouw_leerstijl_positie(onderdelen())
        self.assertEqual((positie["cx"], positie["cy"]), (143, 203))
        self.assertEqual(positie["pragmatisme"], 5)
        self.assertEqual(positie["orde_structuur"], 2)
        self.assertIn("meer creatief", positie["omschrijving"])

    def test_axis_orientation_at_all_corners_and_center(self):
        for x, y, cx, cy in [(1, 1, 63, 223), (1, 9, 63, 63),
                              (9, 1, 223, 223), (9, 9, 223, 63),
                              (5, 5, 143, 143), (7, 5, 183, 143)]:
            with self.subTest(x=x, y=y):
                positie = bouw_leerstijl_positie(onderdelen(x, y))
                self.assertEqual((positie["cx"], positie["cy"]), (cx, cy))

    def test_missing_scores_do_not_fabricate_position(self):
        self.assertIsNone(bouw_leerstijl_positie([]))
        self.assertIsNone(bouw_leerstijl_positie(onderdelen()[:1]))
        self.assertIsNone(bouw_leerstijl_positie([
            {"naam": "Eigenwaarde", "cijfer": 7},
        ]))

    def test_invalid_scores_are_not_clamped_or_shown(self):
        for value in [None, "7", True, False, 0, 10, -1, float("nan"), float("inf")]:
            for x, y in [(value, 5), (5, value)]:
                with self.subTest(x=x, y=y):
                    self.assertIsNone(bouw_leerstijl_positie(onderdelen(x, y)))

    def test_names_are_case_and_whitespace_insensitive(self):
        positie = bouw_leerstijl_positie([
            {"naam": "  PRAGMATISME  ", "cijfer": 5},
            {"naam": "Orde en   structuur", "cijfer": 2},
        ])
        self.assertEqual((positie["cx"], positie["cy"]), (143, 203))

    def test_conflicting_duplicate_scores_do_not_produce_position(self):
        self.assertIsNone(bouw_leerstijl_positie(onderdelen() + [
            {"naam": "Pragmatisme", "cijfer": 9},
        ]))


if __name__ == "__main__":
    unittest.main()
