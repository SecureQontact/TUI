import unittest

from qontact_tui.domain import (
    validate_motivation,
    validate_rejection_reason,
    validate_hours,
    validate_registration,
)


class TestDomain(unittest.TestCase):

    def test_valid_motivation(self):
        self.assertTrue(validate_motivation("a" * 20))
        self.assertTrue(validate_motivation("a" * 500))

    def test_invalid_motivation(self):
        self.assertFalse(validate_motivation("a" * 19))
        self.assertFalse(validate_motivation("a" * 501))
        self.assertFalse(validate_motivation(" " * 25))

    def test_valid_rejection_reason(self):
        self.assertTrue(validate_rejection_reason("a" * 10))
        self.assertTrue(validate_rejection_reason("a" * 500))

    def test_invalid_rejection_reason(self):
        self.assertFalse(validate_rejection_reason("a" * 9))
        self.assertFalse(validate_rejection_reason("a" * 501))

    def test_valid_hours(self):
        self.assertTrue(validate_hours(1))
        self.assertTrue(validate_hours(24))
        self.assertTrue(validate_hours(168))

    def test_invalid_hours(self):
        self.assertFalse(validate_hours(0))
        self.assertFalse(validate_hours(169))
        self.assertFalse(validate_hours(True))
        self.assertFalse(validate_hours(-1))

    def test_valid_registration(self):
        self.assertTrue(validate_registration(
            "silvia_test",
            "silvia@studenti.unical.it",
            "Password123!",
            "Password123!",
            "Silvia",
            "Test"
        ))

    def test_invalid_registration(self):
        self.assertFalse(validate_registration(
            "silvia_test",
            "silvia@gmail.com",
            "Password123!",
            "Password123!",
            "Silvia",
            "Test"
        ))

        self.assertFalse(validate_registration(
            "silvia_test",
            "silvia@studenti.unical.it",
            "Password123!",
            "Password456!",
            "Silvia",
            "Test"
        ))

        self.assertFalse(validate_registration(
            "silvia test",
            "silvia@studenti.unical.it",
            "Password123!",
            "Password123!",
            "Silvia",
            "Test"
        ))


if __name__ == "__main__":
    unittest.main()
