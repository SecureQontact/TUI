import unittest
from unittest.mock import patch, Mock

from qontact_tui.api_client import ApiClient


class TestApiClient(unittest.TestCase):

    def setUp(self):
        self.api = ApiClient()

    def create_response(self, data=None):
        response = Mock()
        response.raise_for_status.return_value = None

        if data is None:
            response.content = b""
        else:
            response.content = b'{"result": "ok"}'
            response.json.return_value = data

        return response

    @patch("qontact_tui.api_client.requests.Session.request")
    def test_login(self, mock_request):
        mock_request.return_value = self.create_response(
            {"key": "abc123"}
        )

        result = self.api.login("studente", "password")

        self.assertEqual(result, {"key": "abc123"})
        self.assertEqual(self.api.token, "abc123")

        args, kwargs = mock_request.call_args
        self.assertEqual(args[0], "POST")
        self.assertEqual(args[1], "http://127.0.0.1:8000/api/v1/auth/login/")

    @patch("qontact_tui.api_client.requests.Session.request")
    def test_login_with_token(self, mock_request):
        mock_request.return_value = self.create_response(
            {"token": "xyz123"}
        )

        self.api.login("studente", "password")

        self.assertEqual(self.api.token, "xyz123")

    @patch("qontact_tui.api_client.requests.Session.request")
    def test_login_without_token(self, mock_request):
        mock_request.return_value = self.create_response(
            {"detail": "ok"}
        )

        result = self.api.login("studente", "password")

        self.assertIsNone(self.api.token)
        self.assertEqual(result, {"detail": "ok"})

    @patch("qontact_tui.api_client.requests.Session.request")
    def test_get_current_user(self, mock_request):
        expected = {
            "username": "studente",
            "role": "Student"
        }
        mock_request.return_value = self.create_response(expected)

        result = self.api.get_current_user()

        self.assertEqual(result, expected)
        mock_request.assert_called_once()

    @patch("qontact_tui.api_client.requests.Session.request")
    def test_get_professors(self, mock_request):
        expected = {"results": []}
        mock_request.return_value = self.create_response(expected)

        result = self.api.get_professors()

        self.assertEqual(result, expected)

        args, kwargs = mock_request.call_args
        self.assertEqual(args[1], "http://127.0.0.1:8000/api/v1/professor/")

    @patch("qontact_tui.api_client.requests.Session.request")
    def test_get_permissions(self, mock_request):
        expected = {"results": []}
        mock_request.return_value = self.create_response(expected)

        result = self.api.get_permissions()

        self.assertEqual(result, expected)

        args, kwargs = mock_request.call_args
        self.assertEqual(args[1], "http://127.0.0.1:8000/api/v1/requests/mine/")

    @patch("qontact_tui.api_client.requests.Session.request")
    def test_request_permission(self, mock_request):
        expected = {"id": 1}
        mock_request.return_value = self.create_response(expected)

        result = self.api.request_permission(
            1, "Motivazione valida"
        )

        self.assertEqual(result, expected)

        kwargs = mock_request.call_args.kwargs
        self.assertEqual(
            kwargs["json"],
            {
                "professor": 1,
                "motivation": "Motivazione valida"
            }
        )

    @patch("qontact_tui.api_client.requests.Session.request")
    def test_approve_permission(self, mock_request):
        expected = {"state": "APPROVED"}
        mock_request.return_value = self.create_response(expected)

        result = self.api.approve_permission(1, 24)

        self.assertEqual(result, expected)

        kwargs = mock_request.call_args.kwargs
        self.assertEqual(kwargs["json"], {"hours": 24})

    @patch("qontact_tui.api_client.requests.Session.request")
    def test_reject_permission(self, mock_request):
        expected = {"state": "REJECTED"}
        mock_request.return_value = self.create_response(expected)

        result = self.api.reject_permission(1, "Motivo valido")

        self.assertEqual(result, expected)

        kwargs = mock_request.call_args.kwargs
        self.assertEqual(kwargs["json"], {"reason": "Motivo valido"})

    @patch("qontact_tui.api_client.requests.Session.request")
    def test_revoke_permission(self, mock_request):
        expected = {"state": "REVOKED"}
        mock_request.return_value = self.create_response(expected)

        result = self.api.revoke_permission(1)

        self.assertEqual(result, expected)

    @patch("qontact_tui.api_client.requests.Session.request")
    def test_initiate_call(self, mock_request):
        expected = {"status": "call connected"}
        mock_request.return_value = self.create_response(expected)

        result = self.api.initiate_call(1)

        self.assertEqual(result, expected)

        args, kwargs = mock_request.call_args
        self.assertEqual(
            args[1],
            "http://127.0.0.1:8000/api/v1/calls/1/initiate/"
        )

    @patch("qontact_tui.api_client.requests.Session.request")
    def test_request_without_content(self, mock_request):
        mock_request.return_value = self.create_response()

        result = self.api.get_professors()

        self.assertIsNone(result)

    @patch("qontact_tui.api_client.requests.Session.request")
    def test_authorization_header(self, mock_request):
        self.api.token = "abc123"
        mock_request.return_value = self.create_response(
            {"results": []}
        )

        self.api.get_professors()

        self.assertEqual(
            self.api.session.headers["Authorization"],
            "Token abc123"
        )


if __name__ == "__main__":
    unittest.main()
