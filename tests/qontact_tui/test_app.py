import unittest
from unittest.mock import patch, Mock

from qontact_tui.app import App
from qontact_tui import api


class TestApp(unittest.TestCase):

    def setUp(self):
        self.app = App()

    @patch("qontact_tui.app.Menu.run")
    def test_run(self, mock_run):
        self.app.run()
        mock_run.assert_called_once()

    @patch("builtins.input", return_value="silvia")
    @patch("qontact_tui.app.getpass.getpass", return_value="Password123!")
    @patch("builtins.print")
    @patch("qontact_tui.app.api.login", return_value=None)
    def test_login_failed(self, mock_login, mock_print, mock_password, mock_input):
        self.app._App__login()

        mock_login.assert_called_once_with("silvia", "Password123!")
        mock_print.assert_any_call("Login failed. Please, try again.")

    @patch("builtins.input", return_value="silvia")
    @patch("qontact_tui.app.getpass.getpass", return_value="Password123!")
    @patch("builtins.print")
    @patch("qontact_tui.app.api.login", side_effect=api.ApiUnavailable)
    def test_login_server_unavailable(self, mock_login, mock_print, mock_password, mock_input):
        self.app._App__login()

        mock_print.assert_any_call(
            "Server not reachable. Please, try again later."
        )

    @patch("builtins.input", return_value="silvia")
    @patch("qontact_tui.app.getpass.getpass", return_value="Password123!")
    @patch("builtins.print")
    @patch("qontact_tui.app.api.current_user", return_value=None)
    @patch("qontact_tui.app.api.login", return_value="abc123")
    def test_login_current_user_failed(
        self, mock_login, mock_current_user, mock_print, mock_password, mock_input
    ):
        self.app._App__login()

        mock_current_user.assert_called_once_with("abc123")
        mock_print.assert_any_call("Login failed. Please, try again.")
        self.assertIsNone(self.app._App__key)

    @patch("qontact_tui.app.Menu.run")
    @patch("builtins.input", return_value="silvia")
    @patch("qontact_tui.app.getpass.getpass", return_value="Password123!")
    @patch("builtins.print")
    @patch(
        "qontact_tui.app.api.current_user",
        return_value={
            "first_name": "Silvia",
            "last_name": "Test",
            "role": "Student",
        },
    )
    @patch("qontact_tui.app.api.login", return_value="abc123")
    def test_student_login(
        self, mock_login, mock_current_user, mock_print,
        mock_password, mock_input, mock_menu_run
    ):
        self.app._App__login()

        mock_login.assert_called_once_with("silvia", "Password123!")
        mock_current_user.assert_called_once_with("abc123")
        mock_print.assert_any_call("Welcome Silvia Test (Student)")
        self.assertIsNone(self.app._App__key)

    @patch("qontact_tui.app.Menu.run")
    @patch("builtins.input", return_value="silvia")
    @patch("qontact_tui.app.getpass.getpass", return_value="Password123!")
    @patch("builtins.print")
    @patch(
        "qontact_tui.app.api.current_user",
        return_value={
            "first_name": "Silvia",
            "last_name": "Test",
            "role": "Professor",
        },
    )
    @patch("qontact_tui.app.api.login", return_value="abc123")
    def test_professor_login(
        self, mock_login, mock_current_user, mock_print,
        mock_password, mock_input, mock_menu_run
    ):
        self.app._App__login()

        mock_print.assert_any_call("Welcome Silvia Test (Professor)")
        self.assertIsNone(self.app._App__key)

    @patch("builtins.input", return_value="silvia")
    @patch("qontact_tui.app.getpass.getpass", return_value="Password123!")
    @patch("builtins.print")
    @patch(
        "qontact_tui.app.api.current_user",
        return_value={
            "first_name": "Silvia",
            "last_name": "Test",
            "role": "Admin",
        },
    )
    @patch("qontact_tui.app.api.login", return_value="abc123")
    def test_unsupported_role(
        self, mock_login, mock_current_user, mock_print,
        mock_password, mock_input
    ):
        self.app._App__login()

        mock_print.assert_any_call("This account cannot use the TUI.")
        self.assertIsNone(self.app._App__key)

    @patch("builtins.print")
    @patch("qontact_tui.app.api.logout", return_value={"detail": "success"})
    def test_logout(self, mock_logout, mock_print):
        self.app._App__key = "abc123"

        self.app._App__logout()

        mock_logout.assert_called_once_with("abc123")
        self.assertIsNone(self.app._App__key)
        mock_print.assert_called_once_with("Logged out.")

    @patch("builtins.print")
    @patch("qontact_tui.app.api.logout", side_effect=api.ApiUnavailable)
    def test_logout_server_unavailable(self, mock_logout, mock_print):
        self.app._App__key = "abc123"

        self.app._App__logout()

        mock_logout.assert_called_once_with("abc123")
        self.assertIsNone(self.app._App__key)
        mock_print.assert_called_once_with(
            "Server not reachable. Please, try again later."
        )

    @patch("builtins.print")
    @patch("qontact_tui.app.api.logout", return_value=None)
    def test_logout_failed(self, mock_logout, mock_print):
        self.app._App__key = "abc123"

        self.app._App__logout()

        mock_logout.assert_called_once_with("abc123")
        self.assertIsNone(self.app._App__key)
        mock_print.assert_called_once_with(
            "Logout failed. Please, try again."
        )

    @patch("builtins.print")
    @patch("qontact_tui.app.api.professor_list", return_value=None)
    def test_professor_list_failed(self, mock_list, mock_print):
        self.app._App__key = "abc123"

        self.app._App__professor_list()

        mock_print.assert_any_call(
            "Unable to load the professors. Please, try again."
        )

    @patch("builtins.print")
    @patch("qontact_tui.app.api.professor_list", return_value=[])
    def test_professor_list_empty(self, mock_list, mock_print):
        self.app._App__key = "abc123"

        self.app._App__professor_list()

        mock_print.assert_any_call("No professors found.")

    @patch("builtins.print")
    @patch("qontact_tui.app.api.professor_list", side_effect=api.ApiUnavailable)
    def test_professor_list_server_unavailable(self, mock_list, mock_print):
        self.app._App__key = "abc123"

        self.app._App__professor_list()

        mock_print.assert_any_call(
            "Server not reachable. Please, try again later."
        )

    @patch("builtins.print")
    @patch(
        "qontact_tui.app.api.professor_list",
        return_value=[
            {
                "id": 1,
                "username": "prof1",
                "first_name": "Mario",
                "last_name": "Rossi",
            }
        ],
    )
    def test_professor_list_success(self, mock_list, mock_print):
        self.app._App__key = "abc123"

        self.app._App__professor_list()

        self.assertTrue(
            any(
                call.args[0].startswith("  ID  USERNAME")
                for call in mock_print.call_args_list
            )
        )


    @patch("builtins.print")
    @patch("qontact_tui.app.api.register", return_value={"key": "abc123"})
    @patch("qontact_tui.app.getpass.getpass",
           side_effect=["Password123!", "Password123!"])
    @patch("builtins.input",
           side_effect=[
               "silvia",
               "silvia@studenti.unical.it",
               "Silvia",
               "Test"
           ])
    def test_register_success(
        self, mock_input, mock_password, mock_register, mock_print
    ):
        self.app._App__register()

        mock_register.assert_called_once_with(
            "silvia",
            "silvia@studenti.unical.it",
            "Password123!",
            "Password123!",
            "Silvia",
            "Test"
        )
        mock_print.assert_called_once_with("Registration successful.")

    @patch("builtins.print")
    @patch("qontact_tui.app.api.register")
    @patch("qontact_tui.app.getpass.getpass",
           side_effect=["Password123!", "Password123!"])
    @patch("builtins.input",
           side_effect=[
               "silvia!",
               "silvia@studenti.unical.it",
               "Silvia",
               "Test"
           ])
    def test_register_invalid_data(
        self, mock_input, mock_password, mock_register, mock_print
    ):
        self.app._App__register()

        mock_register.assert_not_called()
        mock_print.assert_called_once_with(
            "Invalid registration data. Please, try again."
        )

    @patch("builtins.print")
    @patch("qontact_tui.app.api.register", side_effect=api.ApiUnavailable)
    @patch("qontact_tui.app.getpass.getpass",
           side_effect=["Password123!", "Password123!"])
    @patch("builtins.input",
           side_effect=[
               "silvia",
               "silvia@studenti.unical.it",
               "Silvia",
               "Test"
           ])
    def test_register_server_unavailable(
        self, mock_input, mock_password, mock_register, mock_print
    ):
        self.app._App__register()

        mock_register.assert_called_once()
        mock_print.assert_called_once_with(
            "Server not reachable. Please, try again later."
        )

    @patch("builtins.print")
    @patch("qontact_tui.app.api.register", return_value=None)
    @patch("qontact_tui.app.getpass.getpass",
           side_effect=["Password123!", "Password123!"])
    @patch("builtins.input", side_effect=[
        "silvia",
        "silvia@studenti.unical.it",
        "Silvia",
        "Test"
    ])
    def test_register_failed(
        self, mock_input, mock_password, mock_register, mock_print
    ):
        self.app._App__register()

        mock_register.assert_called_once()
        mock_print.assert_called_once_with(
            "Registration failed. Please, try again."
        )

    @patch("builtins.print")
    @patch("qontact_tui.app.api.create_request", return_value={"id": 1})
    @patch("builtins.input", side_effect=[
        "2",
        "This is a sufficiently long motivation."
    ])
    def test_new_request_success(self, mock_input, mock_create, mock_print):
        self.app._App__key = "abc123"

        self.app._App__new_request()

        mock_create.assert_called_once_with(
            "abc123",
            2,
            "This is a sufficiently long motivation."
        )
        mock_print.assert_called_once_with(
            "Request created successfully."
        )

    @patch("builtins.print")
    @patch("qontact_tui.app.api.create_request")
    @patch("builtins.input", side_effect=["abc", "Valid motivation long enough."])
    def test_new_request_invalid_id(self, mock_input, mock_create, mock_print):
        self.app._App__key = "abc123"

        self.app._App__new_request()

        mock_create.assert_not_called()
        mock_print.assert_called_once_with(
            "Invalid professor ID or motivation. Please, try again."
        )

    @patch("builtins.print")
    @patch(
        "qontact_tui.app.api.create_request",
        side_effect=api.ApiUnavailable
    )
    @patch("builtins.input", side_effect=[
        "2",
        "This is a sufficiently long motivation."
    ])
    def test_new_request_server_unavailable(
        self, mock_input, mock_create, mock_print
    ):
        self.app._App__key = "abc123"

        self.app._App__new_request()

        mock_create.assert_called_once()
        mock_print.assert_called_once_with(
            "Server not reachable. Please, try again later."
        )

    @patch("builtins.print")
    @patch("qontact_tui.app.api.create_request", return_value=None)
    @patch("builtins.input", side_effect=[
        "2",
        "This is a sufficiently long motivation."
    ])
    def test_new_request_failed(self, mock_input, mock_create, mock_print):
        self.app._App__key = "abc123"

        self.app._App__new_request()

        mock_create.assert_called_once()
        mock_print.assert_called_once_with(
            "Request creation failed. Please, try again."
        )

    @patch("builtins.print")
    @patch(
        "qontact_tui.app.api.my_requests",
        return_value=[{"id": 1, "motivation": "Study"}]
    )
    def test_my_requests_success(self, mock_requests, mock_print):
        self.app._App__key = "abc123"

        self.app._App__my_requests()

        mock_requests.assert_called_once_with("abc123")
        mock_print.assert_any_call("Your requests:")
        mock_print.assert_any_call(
            {"id": 1, "motivation": "Study"}
        )

    @patch("builtins.print")
    @patch("qontact_tui.app.api.my_requests", return_value=[])
    def test_my_requests_empty(self, mock_requests, mock_print):
        self.app._App__key = "abc123"

        self.app._App__my_requests()

        mock_requests.assert_called_once_with("abc123")
        mock_print.assert_called_once_with("You have no requests.")

    @patch("builtins.print")
    @patch(
        "qontact_tui.app.api.my_requests",
        side_effect=api.ApiUnavailable
    )
    def test_my_requests_server_unavailable(self, mock_requests, mock_print):
        self.app._App__key = "abc123"

        self.app._App__my_requests()

        mock_requests.assert_called_once_with("abc123")
        mock_print.assert_called_once_with(
            "Server not reachable. Please, try again later."
        )

    @patch("builtins.print")
    @patch("qontact_tui.app.api.my_requests", return_value=None)
    def test_my_requests_failed(self, mock_requests, mock_print):
        self.app._App__key = "abc123"

        self.app._App__my_requests()

        mock_requests.assert_called_once_with("abc123")
        mock_print.assert_called_once_with(
            "Unable to load your requests. Please, try again."
        )

    @patch("builtins.print")
    @patch(
        "qontact_tui.app.api.initiate_call",
        return_value={"status": "call connected"}
    )
    @patch("builtins.input", return_value="8")
    def test_start_call_success(
        self, mock_input, mock_initiate, mock_print
    ):
        self.app._App__key = "abc123"

        self.app._App__start_call()

        mock_initiate.assert_called_once_with("abc123", 8)
        mock_print.assert_called_once_with("Call started successfully.")

    @patch("builtins.print")
    @patch("qontact_tui.app.api.initiate_call")
    @patch("builtins.input", return_value="abc")
    def test_start_call_invalid_id(
        self, mock_input, mock_initiate, mock_print
    ):
        self.app._App__key = "abc123"

        self.app._App__start_call()

        mock_initiate.assert_not_called()
        mock_print.assert_called_once_with(
            "Invalid request ID. Please, try again."
        )

    @patch("builtins.print")
    @patch(
        "qontact_tui.app.api.initiate_call",
        side_effect=api.ApiUnavailable
    )
    @patch("builtins.input", return_value="8")
    def test_start_call_server_unavailable(
        self, mock_input, mock_initiate, mock_print
    ):
        self.app._App__key = "abc123"

        self.app._App__start_call()

        mock_initiate.assert_called_once_with("abc123", 8)
        mock_print.assert_called_once_with(
            "Server not reachable. Please, try again later."
        )

    @patch("builtins.print")
    @patch("qontact_tui.app.api.initiate_call", return_value=None)
    @patch("builtins.input", return_value="8")
    def test_start_call_failed(
        self, mock_input, mock_initiate, mock_print
    ):
        self.app._App__key = "abc123"

        self.app._App__start_call()

        mock_initiate.assert_called_once_with("abc123", 8)
        mock_print.assert_called_once_with(
            "Unable to start the call. Please, try again."
        )

    @patch("builtins.print")
    @patch(
        "qontact_tui.app.api.received_requests",
        return_value=[{"id": 1, "motivation": "Study"}]
    )
    def test_received_requests_success(self, mock_requests, mock_print):
        self.app._App__key = "abc123"

        self.app._App__received_requests()

        mock_requests.assert_called_once_with("abc123")
        mock_print.assert_any_call("Received requests:")
        mock_print.assert_any_call(
            {"id": 1, "motivation": "Study"}
        )

    @patch("builtins.print")
    @patch("qontact_tui.app.api.received_requests", return_value=[])
    def test_received_requests_empty(self, mock_requests, mock_print):
        self.app._App__key = "abc123"

        self.app._App__received_requests()

        mock_requests.assert_called_once_with("abc123")
        mock_print.assert_called_once_with("You have no received requests.")

    @patch("builtins.print")
    @patch(
        "qontact_tui.app.api.received_requests",
        side_effect=api.ApiUnavailable
    )
    def test_received_requests_server_unavailable(
        self, mock_requests, mock_print
    ):
        self.app._App__key = "abc123"

        self.app._App__received_requests()

        mock_requests.assert_called_once_with("abc123")
        mock_print.assert_called_once_with(
            "Server not reachable. Please, try again later."
        )

    @patch("builtins.print")
    @patch(
        "qontact_tui.app.api.received_requests",
        return_value=None
    )
    def test_received_requests_failed(self, mock_requests, mock_print):
        self.app._App__key = "abc123"

        self.app._App__received_requests()

        mock_requests.assert_called_once_with("abc123")
        mock_print.assert_called_once_with(
            "Unable to load received requests. Please, try again."
        )

    @patch("builtins.print")
    @patch(
        "qontact_tui.app.api.approve_request",
        return_value={"id": 7, "state": "APPROVED"}
    )
    @patch("builtins.input", side_effect=["7", "24"])
    def test_approve_request_success(
        self, mock_input, mock_approve, mock_print
    ):
        self.app._App__key = "abc123"

        self.app._App__approve_request()

        mock_approve.assert_called_once_with("abc123", 7, 24)
        mock_print.assert_called_once_with(
            "Request approved successfully."
        )

    @patch("builtins.print")
    @patch("qontact_tui.app.api.approve_request")
    @patch("builtins.input", side_effect=["abc", "24"])
    def test_approve_request_invalid_id(
        self, mock_input, mock_approve, mock_print
    ):
        self.app._App__key = "abc123"

        self.app._App__approve_request()

        mock_approve.assert_not_called()
        mock_print.assert_called_once_with(
            "Invalid request ID or hours. Please, try again."
        )

    @patch("builtins.print")
    @patch(
        "qontact_tui.app.api.approve_request",
        side_effect=api.ApiUnavailable
    )
    @patch("builtins.input", side_effect=["7", "24"])
    def test_approve_request_server_unavailable(
        self, mock_input, mock_approve, mock_print
    ):
        self.app._App__key = "abc123"

        self.app._App__approve_request()

        mock_approve.assert_called_once_with("abc123", 7, 24)
        mock_print.assert_called_once_with(
            "Server not reachable. Please, try again later."
        )

    @patch("builtins.print")
    @patch("qontact_tui.app.api.approve_request", return_value=None)
    @patch("builtins.input", side_effect=["7", "24"])
    def test_approve_request_failed(
        self, mock_input, mock_approve, mock_print
    ):
        self.app._App__key = "abc123"

        self.app._App__approve_request()

        mock_approve.assert_called_once_with("abc123", 7, 24)
        mock_print.assert_called_once_with(
            "Request approval failed. Please, try again."
        )

    @patch("builtins.print")
    @patch(
        "qontact_tui.app.api.reject_request",
        return_value={"id": 7, "state": "REJECTED"}
    )
    @patch(
        "builtins.input",
        side_effect=["7", "Insufficient information"]
    )
    def test_reject_request_success(
        self, mock_input, mock_reject, mock_print
    ):
        self.app._App__key = "abc123"

        self.app._App__reject_request()

        mock_reject.assert_called_once_with(
            "abc123", 7, "Insufficient information"
        )
        mock_print.assert_called_once_with(
            "Request rejected successfully."
        )

    @patch("builtins.print")
    @patch(
        "qontact_tui.app.api.reject_request",
        return_value={"id": 7, "state": "REJECTED"}
    )
    @patch(
        "builtins.input",
        side_effect=["7", "Insufficient information"]
    )
    def test_reject_request_success(
        self, mock_input, mock_reject, mock_print
    ):
        self.app._App__key = "abc123"

        self.app._App__reject_request()

        mock_reject.assert_called_once_with(
            "abc123", 7, "Insufficient information"
        )
        mock_print.assert_called_once_with(
            "Request rejected successfully."
        )

    @patch("builtins.print")
    @patch(
        "qontact_tui.app.api.reject_request",
        side_effect=api.ApiUnavailable
    )
    @patch(
        "builtins.input",
        side_effect=["7", "Insufficient information"]
    )
    def test_reject_request_server_unavailable(
        self, mock_input, mock_reject, mock_print
    ):
        self.app._App__key = "abc123"

        self.app._App__reject_request()

        mock_reject.assert_called_once_with(
            "abc123", 7, "Insufficient information"
        )
        mock_print.assert_called_once_with(
            "Server not reachable. Please, try again later."
        )

    @patch("builtins.print")
    @patch("qontact_tui.app.api.reject_request", return_value=None)
    @patch(
        "builtins.input",
        side_effect=["7", "Insufficient information"]
    )
    def test_reject_request_failed(
        self, mock_input, mock_reject, mock_print
    ):
        self.app._App__key = "abc123"

        self.app._App__reject_request()

        mock_reject.assert_called_once_with(
            "abc123", 7, "Insufficient information"
        )
        mock_print.assert_called_once_with(
            "Request rejection failed. Please, try again."
        )

    @patch("builtins.print")
    @patch(
        "qontact_tui.app.api.revoke_request",
        return_value={"id": 7, "state": "REVOKED"}
    )
    @patch("builtins.input", return_value="7")
    def test_revoke_request_success(
        self, mock_input, mock_revoke, mock_print
    ):
        self.app._App__key = "abc123"

        self.app._App__revoke_request()

        mock_revoke.assert_called_once_with("abc123", 7)
        mock_print.assert_called_once_with(
            "Request revoked successfully."
        )

    @patch("builtins.print")
    @patch("qontact_tui.app.api.revoke_request")
    @patch("builtins.input", return_value="abc")
    def test_revoke_request_invalid_id(
        self, mock_input, mock_revoke, mock_print
    ):
        self.app._App__key = "abc123"

        self.app._App__revoke_request()

        mock_revoke.assert_not_called()
        mock_print.assert_called_once_with(
            "Invalid request ID. Please, try again."
        )

    @patch("builtins.print")
    @patch(
        "qontact_tui.app.api.revoke_request",
        side_effect=api.ApiUnavailable
    )
    @patch("builtins.input", return_value="7")
    def test_revoke_request_server_unavailable(
        self, mock_input, mock_revoke, mock_print
    ):
        self.app._App__key = "abc123"

        self.app._App__revoke_request()

        mock_revoke.assert_called_once_with("abc123", 7)
        mock_print.assert_called_once_with(
            "Server not reachable. Please, try again later."
        )

    @patch("builtins.print")
    @patch("qontact_tui.app.api.revoke_request", return_value=None)
    @patch("builtins.input", return_value="7")
    def test_revoke_request_failed(
        self, mock_input, mock_revoke, mock_print
    ):
        self.app._App__key = "abc123"

        self.app._App__revoke_request()

        mock_revoke.assert_called_once_with("abc123", 7)
        mock_print.assert_called_once_with(
            "Request revocation failed. Please, try again."
        )

if __name__ == "__main__":
    unittest.main()
