import unittest

from qontact_tui.domain import (
    validate_motivation,
    validate_rejection_reason,
    validate_hours,
    validate_registration,
)


from qontact_tui.domain import (
    Motivation,
    Hours,
    EntityId,
    Password,
    PersonName,
    Role,
    Username,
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


    def test_valid_motivation_primitive(self):
        motivation = Motivation("This is a valid motivation.")
        self.assertEqual(motivation.value, "This is a valid motivation.")

    def test_invalid_motivation_primitive(self):
        with self.assertRaises(ValueError):
            Motivation("Too short")

        with self.assertRaises(ValueError):
            Motivation("a" * 501)

        with self.assertRaises(ValueError):
            Motivation(123)

    def test_valid_hours_primitive(self):
        self.assertEqual(Hours(1).value, 1)
        self.assertEqual(Hours(24).value, 24)
        self.assertEqual(Hours(168).value, 168)

    def test_invalid_hours_primitive(self):
        for value in (0, 169, -1, True, "24"):
            with self.assertRaises(ValueError):
                Hours(value)

    def test_valid_entity_id_primitive(self):
        self.assertEqual(EntityId(1).value, 1)
        self.assertEqual(EntityId(100).value, 100)

    def test_invalid_entity_id_primitive(self):
        for value in (0, -1, True, "10"):
            with self.assertRaises(ValueError):
                EntityId(value)

    def test_valid_person_name(self):
        self.assertEqual(PersonName("Silvia").value, "Silvia")
        self.assertEqual(PersonName("Maria Rossi").value, "Maria Rossi")
        self.assertEqual(PersonName("  Silvia  ").value, "Silvia")
        self.assertEqual(PersonName("A" * 20).value, "A" * 20)

    def test_invalid_person_name(self):
        invalid_names = (
            None,
            123,
            "",
            "A" * 21,
            "Silvia123",
            "Silvia-Rossi",
            "Silvia_Rossi",
            "Silvia Rossi!",
            "Silvia  Rossi",
        )

        for name in invalid_names:
            with self.subTest(name=name):
                with self.assertRaises((ValueError, TypeError)):
                    PersonName(name)

    def test_valid_role(self):
        self.assertEqual(Role("Student").value, "Student")
        self.assertEqual(Role("Professor").value, "Professor")
        self.assertEqual(Role("Admin").value, "Admin")
        self.assertIsNone(Role(None).value)

    def test_invalid_role(self):
        invalid_roles = (
            "student",
            "PROFESSOR",
            "Guest",
            "",
            123,
        )

        for role in invalid_roles:
            with self.subTest(role=role):
                with self.assertRaises(ValueError):
                    Role(role)

    def test_valid_username(self):
        self.assertEqual(Username("silvia").value, "silvia")
        self.assertEqual(Username(" silvia ").value, "silvia")
        self.assertEqual(Username("silvia_123.@+-").value, "silvia_123.@+-")
        self.assertEqual(Username("a" * 150).value, "a" * 150)

    def test_invalid_username(self):
        invalid_usernames = (
            "",
            "   ",
            "a" * 151,
            "user name",
            "user/name",
        )

        for username in invalid_usernames:
            with self.subTest(username=username):
                with self.assertRaises(ValueError):
                    Username(username)

    def test_username_wrong_type(self):
        with self.assertRaises(TypeError):
            Username(123)

    def test_valid_password(self):
        password = Password("Password123!")
        self.assertEqual(password.value, "Password123!")

    def test_password_preserves_spaces(self):
        password = Password("  Password123!  ")
        self.assertEqual(password.value, "  Password123!  ")

    def test_invalid_password(self):
        invalid_passwords = (
            "",
            None,
            123,
        )

        for password in invalid_passwords:
            with self.subTest(password=password):
                with self.assertRaises((ValueError, TypeError)):
                    Password(password)

if __name__ == "__main__":
    unittest.main()
