from dataclasses import dataclass

import pytest
from typeguard import TypeCheckError

from qontact_tui.validation.dataclasses import validate_dataclass


#  calls validate_dataclass directly on a fake dataclass created inside the test
def test_validate_dataclass():
    @dataclass()
    class Foo:
        bar: str

    validate_dataclass(Foo('ok'))
    with pytest.raises(TypeCheckError):
        validate_dataclass(Foo(1))


# the way it is really used, as the first line of __post_init__
def test_validate_dataclass_using_post_init():
    @dataclass()
    class Foo:
        bar: str

        def __post_init__(self):
            validate_dataclass(self)

    Foo('ok')
    with pytest.raises(TypeCheckError):
        Foo(1)
