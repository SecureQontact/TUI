"""Domain validation functions for Qontact TUI."""

import re

from dataclasses import dataclass


@dataclass(frozen=True)
class Motivation:
    value: str

    def __post_init__(self) -> None:
        if not isinstance(self.value, str):
            raise ValueError("Invalid motivation.")

        if not 20 <= len(self.value.strip()) <= 500:
            raise ValueError("Invalid motivation.")

        object.__setattr__(self, "value", self.value.strip())


@dataclass(frozen=True)
class Hours:
    value: int

    def __post_init__(self) -> None:
        if (
            not isinstance(self.value, int)
            or isinstance(self.value, bool)
            or not 1 <= self.value <= 168
        ):
            raise ValueError("Invalid hours.")


@dataclass(frozen=True)
class EntityId:
    value: int

    def __post_init__(self) -> None:
        if (
            not isinstance(self.value, int)
            or isinstance(self.value, bool)
            or self.value <= 0
        ):
            raise ValueError("Invalid entity ID.")


def validate_motivation(motivation: str) -> bool:
    """Check that motivation contains 20–500 characters."""
    return 20 <= len(motivation.strip()) <= 500


def validate_rejection_reason(reason: str) -> bool:
    """Check that rejection reason contains 10–500 characters."""
    return 10 <= len(reason.strip()) <= 500


def validate_hours(hours: int) -> bool:
    """Check that permission duration is between 1 and 168 hours."""
    return isinstance(hours, int) and not isinstance(hours, bool) and 1 <= hours <= 168


def validate_registration(
    username: str,
    email: str,
    password1: str,
    password2: str,
    first_name: str,
    last_name: str
) -> bool:
    """Validate student registration data."""

    if not all(
        isinstance(value, str) and value.strip()
        for value in (username, email, password1, password2, first_name, last_name)
    ):
        return False

    if password1 != password2:
        return False

    if not email.lower().endswith("@studenti.unical.it"):
        return False

    if not re.fullmatch(r"[A-Za-z0-9_]+", username):
        return False

    return True


@dataclass(frozen=True)
class PersonName:
    value: str

    def __post_init__(self) -> None:
        if self.value is None:
            raise ValueError("Person name is required.")

        if not isinstance(self.value, str):
            raise TypeError("Person name must be a string.")

        cleaned = self.value.strip()

        if len(cleaned) > 20:
            raise ValueError("Person name must not exceed 20 characters.")

        if re.fullmatch(r"[A-Za-z]+( [A-Za-z]+)*", cleaned) is None:
            raise ValueError("Invalid person name.")

        object.__setattr__(self, "value", cleaned)

    def __str__(self) -> str:
        return self.value
        

@dataclass(frozen=True)
class Role:
    value: str | None

    def __post_init__(self) -> None:
        if self.value not in (None, "Student", "Professor", "Admin"):
            raise ValueError("Invalid role.")


@dataclass(frozen=True)
class Username:
    value: str

    def __post_init__(self) -> None:
        if not isinstance(self.value, str):
            raise TypeError("Username must be a string.")

        cleaned = self.value.strip()

        if not cleaned:
            raise ValueError("Username is required.")

        if len(cleaned) > 150:
            raise ValueError("Username must not exceed 150 characters.")

        if re.fullmatch(r"[\w.@+-]+", cleaned) is None:
            raise ValueError("Invalid username.")

        object.__setattr__(self, "value", cleaned)

    def __str__(self) -> str:
        return self.value

@dataclass(frozen=True)
class Password:
    value: str

    def __post_init__(self) -> None:
        if not isinstance(self.value, str):
            raise TypeError("Password must be a string.")

        if not self.value:
            raise ValueError("Password is required.")
            
