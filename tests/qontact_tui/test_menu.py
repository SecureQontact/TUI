from unittest.mock import patch, Mock

import pytest
from dataclass_type_validator import TypeValidationError
from typeguard import TypeCheckError
from valid8 import ValidationError

from qontact_tui.menu import Description, Key, Entry, Menu


############################### TEST DESCRIPTION ##############################
def test_valide_description():
    assert str(Description('  Login'))=='Login'

def test_invalide_type_description_raise_TypeCheckError():
    with pytest.raises(TypeCheckError):
        Description(12)

def test_description_with_not_valide_length_raise_ValidationError():
    with pytest.raises(ValidationError):
        Description('a'*1001)


############################## TEST KEY ##############################
def test_valide_key():
    assert str(Key('1'))=='1'

def test_invalide_type_key_raise_typecheckerror():
    with pytest.raises(TypeCheckError):
        Key(2)

def test_invalide_length_key_raises_ValidationError():
    with pytest.raises(ValidationError):
        Key('2'*11)


################### TEST  ENTRY ############

def test_entry_must_have_valide_key():
    with pytest.raises(TypeCheckError):
        Entry('1',Description('this is description just for test'))

def test_entry_must_have_valide_description():
    with pytest.raises(TypeCheckError):
        Entry(Key("1"),Description(1))

def test_entry_create_builds_key_and_description():
    entry = Entry.create('2', 'Login')
    assert entry.key == Key('2')
    assert entry.description == Description('Login')
    assert entry.is_exit is False


############ TEST MENU ##########################à

def test_menu_cant_be_create_without_builder():
    with pytest.raises(ValueError):
        menu=Menu(Description("aaaaa"),"key_value")

def test_builder_cannot_build_menu_without_exit_entry():
    builder= Menu.Builder(Description('Qontact'))
    builder.with_entry(Entry.create('1','Login'))
    with pytest.raises(ValueError):
        builder.build()

def test_add_entry_can_add_in_menu_only_with_builder():
    menu = (Menu.Builder(Description('Qontact'))
            .with_entry(Entry.create('0', 'Exit', is_exit=True))
            .build())
    with pytest.raises(ValueError):
        menu._add_entry(Entry.create('1','Login'),"123")

def test_builder_cannot_build_twice():
    builder = Menu.Builder(Description('Qontact')).with_entry(Entry.create('0', 'Exit', is_exit=True))
    builder.build()
    with pytest.raises(ValueError):
        builder.build()

def test_builder_cannot_add_entries_after_build():
    builder = Menu.Builder(Description('Qontact')).with_entry(Entry.create('0', 'Exit', is_exit=True))
    builder.build()
    with pytest.raises(ValueError):
        builder.with_entry(Entry.create('1', 'Login'))

def test_builder_reject_duplicate_key():
    builder = (Menu.Builder(Description('Qontact'))
               .with_entry(Entry.create('0', 'Exit', is_exit=True)))
    with pytest.raises(ValueError):
        builder.with_entry(Entry.create('0', 'Login'))

@patch('builtins.input', side_effect=['1', '0'])
@patch('builtins.print')
def test_run_calls_selected_entry_then_exits(mocked_print, mocked_input):
    action = Mock()
    menu = (Menu.Builder(Description('Qontact'))
            .with_entry(Entry.create('1', 'Login', on_selected=action))
            .with_entry(Entry.create('0', 'Exit', is_exit=True))
            .build())

    menu.run()

    action.assert_called_once()


@patch('builtins.input', side_effect=['17', '0'])
@patch('builtins.print')
def test_run_rejects_non_existing_entry(mocked_print, mocked_input):
    action = Mock()
    menu = (Menu.Builder(Description('Qontact'))
            .with_entry(Entry.create('1', 'Login', on_selected=action))
            .with_entry(Entry.create('0', 'Exit', is_exit=True))
            .build())

    menu.run()

    mocked_print.assert_any_call('Invalid Selection Pls Try Again')
    action.assert_not_called()




# new
@pytest.mark.parametrize('value', ['', '   '])
def test_description_must_not_be_empty(value):
    with pytest.raises(ValidationError):
        Description(value)



def test_description_accepts_1000_chars():
    assert len(Description('a' * 1000).value) == 1000



@pytest.mark.parametrize('value', ['a\nb', 'a\rb', 'a*b', 'a^b', 'a$b'])
def test_description_must_not_contain_special_chars(value):
    with pytest.raises(ValidationError):
        Description(value)


@pytest.mark.parametrize('value', ['', '   '])
def test_key_cannot_be_empty(value):
    with pytest.raises(ValidationError):
        Key(value)



@pytest.mark.parametrize('value', ['a\nb', 'a*b', 'a^b', 'a$b', 'a b'])
def test_key_cannot_contain_special_chars(value):
    with pytest.raises(ValidationError):
        Key(value)


def test_entry_on_selected():
    mocked_on_selected = Mock()
    entry = Entry(Key('1'), Description('Say hi'), on_selected=mocked_on_selected)
    entry.on_selected()
    mocked_on_selected.assert_called_once()


@patch('builtins.print')
def test_entry_on_selected_print_something(mocked_print):
    entry = Entry(Key('1'), Description('Say hi'), on_selected=lambda: print('hi'))
    entry.on_selected()
    mocked_print.assert_called_once_with('hi')



def test_menu_builder_cannot_create_empty_menu():
    builder = Menu.Builder(Description('Qontact'))
    with pytest.raises(ValueError):
        builder.build()
