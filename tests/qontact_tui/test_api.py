import unittest
from unittest.mock import Mock, patch

import requests

from qontact_tui.api import (
    ApiUnavailable,
    _request,
    login,
    current_user,
    logout,
    register,
    professor_list,
    create_request,
    my_requests,
    initiate_call,
    approve_request,
    reject_request,
    revoke_request,
)


class TestApi(unittest.TestCase):

    def setUp(self):
        self.response = Mock()
        self.response.status_code = 200
        self.response.content = b'{"key": "abc123"}'
        self.response.json.return_value = {"key": "abc123"}

    @patch("qontact_tui.api.requests.request")
    def test_request_success(self, mock_request):
        mock_request.return_value = self.response

        result = _request("GET", "/test/")

        self.assertEqual(result, {"key": "abc123"})
        mock_request.assert_called_once()

    @patch("qontact_tui.api.requests.request")
    def test_request_with_token(self, mock_request):
        mock_request.return_value = self.response

        _request("GET", "/test/", key="abc123")

        headers = mock_request.call_args.kwargs["headers"]
        self.assertEqual(headers["Authorization"], "Token abc123")

    @patch("qontact_tui.api.requests.request")
    def test_request_with_data(self, mock_request):
        mock_request.return_value = self.response

        _request("POST", "/test/", data={"name": "Silvia"})

        self.assertEqual(
            mock_request.call_args.kwargs["json"],
            {"name": "Silvia"}
        )

    @patch("qontact_tui.api.requests.request")
    def test_request_empty_response(self, mock_request):
        self.response.content = b""
        mock_request.return_value = self.response

        self.assertEqual(_request("GET", "/test/"), {})

    @patch("qontact_tui.api.requests.request")
    def test_request_http_error(self, mock_request):
        self.response.status_code = 400
        mock_request.return_value = self.response

        self.assertIsNone(_request("GET", "/test/"))

    @patch("qontact_tui.api.requests.request")
    def test_request_network_error(self, mock_request):
        mock_request.side_effect = requests.ConnectionError()

        with self.assertRaises(ApiUnavailable):
            _request("GET", "/test/")

    @patch("qontact_tui.api._request")
    def test_login_success(self, mock):
        mock.return_value = {"key": "abc123"}

        self.assertEqual(login("silvia", "password"), "abc123")

    @patch("qontact_tui.api._request")
    def test_login_without_result(self, mock):
        mock.return_value = None

        self.assertIsNone(login("silvia", "password"))

    @patch("qontact_tui.api._request")
    def test_login_without_key(self, mock):
        mock.return_value = {"detail": "ok"}

        self.assertIsNone(login("silvia", "password"))

    @patch("qontact_tui.api._request")
    def test_current_user(self, mock):
        expected = {"username": "silvia", "role": "Student"}
        mock.return_value = expected

        self.assertEqual(current_user("abc123"), expected)
        mock.assert_called_once_with("GET", "/auth/user/", key="abc123")

    @patch("qontact_tui.api._request")
    def test_logout(self, mock):
        mock.return_value = {"detail": "success"}

        self.assertEqual(logout("abc123"), {"detail": "success"})

    @patch("qontact_tui.api._request")
    def test_register(self, mock):
        mock.return_value = {"key": "abc123"}

        result = register(
            "silvia",
            "silvia@studenti.unical.it",
            "Password123!",
            "Password123!",
            "Silvia",
            "Test"
        )

        self.assertEqual(result, {"key": "abc123"})
        self.assertEqual(mock.call_args.args[0], "POST")
        self.assertEqual(
            mock.call_args.args[1],
            "/auth/registration/"
        )

    @patch("qontact_tui.api._request")
    def test_professor_list(self, mock):
        mock.return_value = {"results": [{"id": 1}]}

        self.assertEqual(professor_list("abc123"), [{"id": 1}])

    @patch("qontact_tui.api._request")
    def test_professor_list_without_result(self, mock):
        mock.return_value = None

        self.assertIsNone(professor_list("abc123"))

    @patch("qontact_tui.api._request")
    def test_create_request(self, mock):
        mock.return_value = {"id": 1}

        result = create_request("abc123", 2, "Valid motivation")

        self.assertEqual(result, {"id": 1})
        self.assertEqual(mock.call_args.args[0], "POST")

    @patch("qontact_tui.api._request")
    def test_my_requests(self, mock):
        mock.return_value = {"results": [{"id": 1}]}

        self.assertEqual(my_requests("abc123"), [{"id": 1}])

    @patch("qontact_tui.api._request")
    def test_my_requests_without_result(self, mock):
        mock.return_value = None

        self.assertIsNone(my_requests("abc123"))

    @patch("qontact_tui.api._request")
    def test_initiate_call(self, mock):
        mock.return_value = {"status": "call connected"}

        self.assertEqual(
            initiate_call("abc123", 8),
            {"status": "call connected"}
        )

    @patch("qontact_tui.api._request")
    def test_approve_request(self, mock):
        mock.return_value = {"state": "APPROVED"}

        self.assertEqual(
            approve_request("abc123", 8, 24),
            {"state": "APPROVED"}
        )

    @patch("qontact_tui.api._request")
    def test_reject_request(self, mock):
        mock.return_value = {"state": "REJECTED"}

        self.assertEqual(
            reject_request("abc123", 8, "Valid reason"),
            {"state": "REJECTED"}
        )

    @patch("qontact_tui.api._request")
    def test_revoke_request(self, mock):
        mock.return_value = {"state": "REVOKED"}

        self.assertEqual(
            revoke_request("abc123", 8),
            {"state": "REVOKED"}
        )


if __name__ == "__main__":
    unittest.main()
