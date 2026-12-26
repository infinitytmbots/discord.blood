"""Offline checks for the command router generator."""

from pathlib import Path
import unittest

from dispatch import render


class DispatchTests(unittest.TestCase):
    def test_scaled_example(self):
        routes = Path(__file__).resolve().parents[1] / "examples/scaled/routes.blood"
        self.assertEqual(render("scaled", ["Ping", "Echo"]), routes.read_text(encoding="utf-8"))

    def test_qualified_types_keep_their_order_and_forward_errors(self):
        source = render("club", ["club.music.Stop", "club.games.Quiz"])
        self.assertLess(source.index("Stop(club.music.Stop)"), source.index("Quiz(club.games.Quiz)"))
        self.assertLess(source.index(".Stop(c) => c.run(ctx)?"), source.index(".Quiz(c) => c.run(ctx)?"))

    def test_duplicate_variant(self):
        with self.assertRaisesRegex(ValueError, "duplicate variant Play"):
            render("club", ["music.Play", "games.Play"])

    def test_invalid_paths(self):
        for path in ["", ".Ping", "club..Ping", "Ping()", "Ping\nEcho"]:
            with self.subTest(path=path), self.assertRaises(ValueError):
                render("club", [path])


if __name__ == "__main__":
    unittest.main()
