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
        mock_request.assert_called_once_with(
            method="GET",
            url="http://localhost:8000/api/v1/test/",
            json=None,
            headers={},
            timeout=10
        )

    @patch("qontact_tui.api.requests.request")
    def test_request_with_token(self, mock_request):
        mock_request.return_value = self.response

        _request("GET", "/test/", key="abc123")

        mock_request.assert_called_once_with(
            method="GET",
            url="http://localhost:8000/api/v1/test/",
            json=None,
            headers={"Authorization": "Token abc123"},
            timeout=10
        )

    @patch("qontact_tui.api.requests.request")
    def test_request_with_data(self, mock_request):
        mock_request.return_value = self.response

        _request("POST", "/test/", data={"name": "Silvia"})

        mock_request.assert_called_once_with(
            method="POST",
            url="http://localhost:8000/api/v1/test/",
            json={"name": "Silvia"},
            headers={},
            timeout=10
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

        result = _request("GET", "/test/")

        self.assertIsNone(result)
        mock_request.assert_called_once_with(
            method="GET",
            url="http://localhost:8000/api/v1/test/",
            json=None,
            headers={},
            timeout=10
        )

    @patch("qontact_tui.api.requests.request")
    def test_request_network_error(self, mock_request):
        mock_request.side_effect = requests.ConnectionError()

        with self.assertRaises(ApiUnavailable):
            _request("GET", "/test/")

        mock_request.assert_called_once_with(
            method="GET",
            url="http://localhost:8000/api/v1/test/",
            json=None,
            headers={},
            timeout=10
        )

    @patch("qontact_tui.api._request")
    def test_login_success(self, mock):
        mock.return_value = {"key": "abc123"}

        result = login("silvia", "password")

        self.assertEqual(result, "abc123")
        mock.assert_called_once_with(
            "POST",
            "/auth/login/",
            data={
                "username": "silvia",
                "password": "password"
            }
        )

    @patch("qontact_tui.api._request")
    def test_login_without_result(self, mock):
        mock.return_value = None

        result = login("silvia", "password")

        self.assertIsNone(result)
        mock.assert_called_once_with(
            "POST",
            "/auth/login/",
            data={
                "username": "silvia",
                "password": "password"
            }
        )

    @patch("qontact_tui.api._request")
    def test_login_without_key(self, mock):
        mock.return_value = {"detail": "ok"}

        result = login("silvia", "password")

        self.assertIsNone(result)
        mock.assert_called_once_with(
            "POST",
            "/auth/login/",
            data={
                "username": "silvia",
                "password": "password"
            }
        )

    @patch("qontact_tui.api._request")
    def test_current_user(self, mock):
        expected = {"username": "silvia", "role": "Student"}
        mock.return_value = expected

        result = current_user("abc123")

        self.assertEqual(result, expected)
        mock.assert_called_once_with(
            "GET",
            "/users/me/",
            key="abc123"
        )

    @patch("qontact_tui.api._request")
    def test_logout(self, mock):
        expected = {"detail": "success"}
        mock.return_value = expected

        result = logout("abc123")

        self.assertEqual(result, expected)
        mock.assert_called_once_with(
            "POST",
            "/auth/logout/",
            key="abc123"
        )

    @patch("qontact_tui.api._request")
    def test_register(self, mock):
        expected = {"key": "abc123"}
        mock.return_value = expected

        result = register(
            "silvia",
            "silvia@studenti.unical.it",
            "Password123!",
            "Password123!",
            "Silvia",
            "Test"
        )

        self.assertEqual(result, expected)
        mock.assert_called_once_with(
            "POST",
            "/auth/registration/",
            data={
                "username": "silvia",
                "email": "silvia@studenti.unical.it",
                "password1": "Password123!",
                "password2": "Password123!",
                "first_name": "Silvia",
                "last_name": "Test"
            }
        )

    @patch("qontact_tui.api._request")
    def test_professor_list(self, mock):
        expected = [{"id": 1}]
        mock.return_value = {"results": expected}

        result = professor_list("abc123")

        self.assertEqual(result, expected)
        mock.assert_called_once_with(
            "GET",
            "/professor/",
            key="abc123"
        )

    @patch("qontact_tui.api._request")
    def test_professor_list_without_result(self, mock):
        mock.return_value = None

        self.assertIsNone(professor_list("abc123"))

        @patch("qontact_tui.api._request")
    def test_create_request(self, mock):
        expected = {"id": 1}
        mock.return_value = expected

        result = create_request(
            "abc123",
            2,
            "Valid motivation"
        )

        self.assertEqual(result, expected)
        mock.assert_called_once_with(
            "POST",
            "/requests/",
            key="abc123",
            data={
                "professor": 2,
                "motivation": "Valid motivation"
            }
        )

    @patch("qontact_tui.api._request")
    def test_my_requests(self, mock):
        expected = [{"id": 1}]
        mock.return_value = {"results": expected}

        result = my_requests("abc123")

        self.assertEqual(result, expected)
        mock.assert_called_once_with(
            "GET",
            "/requests/mine/",
            key="abc123"
        )

    @patch("qontact_tui.api._request")
    def test_my_requests_without_result(self, mock):
        mock.return_value = None

        self.assertIsNone(my_requests("abc123"))

    @patch("qontact_tui.api._request")
    def test_initiate_call(self, mock):
        expected = {"status": "call connected"}
        mock.return_value = expected

        result = initiate_call("abc123", 8)

        self.assertEqual(result, expected)
        mock.assert_called_once_with(
            "POST",
            "/calls/8/initiate/",
            key="abc123"
        )

    @patch("qontact_tui.api._request")
    def test_approve_request(self, mock):
        expected = {"state": "APPROVED"}
        mock.return_value = expected

        result = approve_request("abc123", 8, 24)

        self.assertEqual(result, expected)
        mock.assert_called_once_with(
            "POST",
            "/requests/8/approve/",
            key="abc123",
            data={"hours": 24}
        )

    @patch("qontact_tui.api._request")
    def test_reject_request(self, mock):
        expected = {"state": "REJECTED"}
        mock.return_value = expected

        result = reject_request("abc123", 8, "Valid reason")

        self.assertEqual(result, expected)
        mock.assert_called_once_with(
            "POST",
            "/requests/8/reject/",
            key="abc123",
            data={"reason": "Valid reason"}
        )

    @patch("qontact_tui.api._request")
    def test_revoke_request(self, mock):
        expected = {"state": "REVOKED"}
        mock.return_value = expected

        result = revoke_request("abc123", 8)

        self.assertEqual(result, expected)
        mock.assert_called_once_with(
            "POST",
            "/requests/8/revoke/",
            key="abc123"
        )

if __name__ == "__main__":
    unittest.main()
