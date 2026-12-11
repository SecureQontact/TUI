from unittest.mock import patch, Mock

import pytest  # new
import requests


from qontact_tui.api import login, ApiUnavailable  # new: ApiUnavailable


#put mock obj for requests.post call inside api.py
@patch('qontact_tui.api.requests.post')
def test_login_returns_the_token(mocked_post):
    mocked_post.return_value = Mock(status_code=200, json=lambda: {'key': 'abc123'})

    #this login call mocked_post
    assert login('mario', 'Secret-123') == 'abc123'


@patch('qontact_tui.api.requests.post')
def test_login_with_wrong_credentials_return_none(mocked_post):
    mocked_post.return_value = Mock(status_code=400)
    #login call mocked_post and
    assert login('mario', 'wrong') == None


# new: server down is now an ApiUnavailable exception, not None
@patch('qontact_tui.api.requests.post', side_effect=requests.ConnectionError)
def test_login_with_server_down_raises_api_unavailable(mocked_post):
    with pytest.raises(ApiUnavailable):
        login('mario', 'Secret-123')


# new: a timeout is handled the same way
@patch('qontact_tui.api.requests.post', side_effect=requests.Timeout)
def test_login_with_timeout_raises_api_unavailable(mocked_post):
    with pytest.raises(ApiUnavailable):
        login('mario', 'Secret-123')


