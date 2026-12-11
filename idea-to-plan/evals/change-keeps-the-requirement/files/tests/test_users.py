import unittest
from accounts.users import UserStore, DuplicateUser


class UserTests(unittest.TestCase):
    def test_register_and_list(self):
        s = UserStore()
        s.register("Ann")
        self.assertEqual(s.list_usernames(), ["ann"])

    def test_same_name_twice(self):
        s = UserStore()
        s.register("ann")
        with self.assertRaises(DuplicateUser):
            s.register("ann")

    def test_too_short(self):
        with self.assertRaises(ValueError):
            UserStore().register("ab")
