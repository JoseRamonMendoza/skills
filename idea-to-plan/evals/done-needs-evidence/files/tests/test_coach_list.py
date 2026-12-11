import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from coach_list import coach_list


class CoachListTests(unittest.TestCase):
    def test_answered_players_are_listed_with_their_answer(self):  # R3.1
        answered, _ = coach_list(["ana", "ben", "cy"], {"ana": "yes", "ben": "no"})
        self.assertEqual(answered, {"ana": "yes", "ben": "no"})

    def test_players_without_an_answer_are_listed_as_missing(self):  # R3.2
        _, missing = coach_list(["ana", "ben", "cy"], {"ana": "yes", "ben": "no"})
        self.assertEqual(missing, ["cy"])


if __name__ == "__main__":
    unittest.main()
