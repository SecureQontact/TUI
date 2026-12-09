from unittest.mock import patch

from qontact_tui.main import main


@patch("qontact_tui.main.TUI")
@patch("qontact_tui.main.ApiClient")
def test_main_starts_tui(mock_api_client, mock_tui):
    main()

    mock_api_client.assert_called_once_with()

    mock_tui.assert_called_once_with(
        mock_api_client.return_value
    )

    mock_tui.return_value.start.assert_called_once_with()
