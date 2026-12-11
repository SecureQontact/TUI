from unittest.mock import patch

from qontact_tui.__main__ import main


@patch('builtins.input', side_effect=['0'])     # new: the App's exit key is '0' (was '4' in the test menu)
@patch('builtins.print')
def test_main_runs_the_menu(mocked_print, mocked_input):
    main('__main__')
    mocked_input.assert_called()                # the menu started and asked for a key


@patch('builtins.input')
def test_main_does_nothing_when_imported(mocked_input):
    main('qontact_tui.__main__')
    mocked_input.assert_not_called()            # imported by a test: no menu
