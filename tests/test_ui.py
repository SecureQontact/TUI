import unittest
from unittest.mock import Mock, patch

from qontact_tui.ui import TUI


class TestTUI(unittest.TestCase):

    def setUp(self):
        self.api = Mock()
        self.tui = TUI(self.api)

    @patch("builtins.input", side_effect=["0"])
    @patch("builtins.print")
    def test_start_exit(self, mock_print, mock_input):
        self.tui.start()
        mock_print.assert_any_call("Arrivederci!")

    @patch("builtins.input", side_effect=["invalid", "0"])
    @patch("builtins.print")
    def test_start_invalid_choice(self, mock_print, mock_input):
        self.tui.start()
        mock_print.assert_any_call("Scelta non valida.")

    @patch("builtins.input", side_effect=["1", "utente", "password", "0"])
    @patch("builtins.print")
    def test_start_login(self, mock_print, mock_input):
        self.api.get_current_user.return_value = {
            "username": "utente",
            "role": "Student"
        }

        self.tui.login = Mock()
        self.tui.start()

        self.tui.login.assert_called_once()

    @patch("builtins.input", side_effect=["utente", "password"])
    @patch("builtins.print")
    def test_login_student(self, mock_print, mock_input):
        self.api.get_current_user.return_value = {
            "username": "utente",
            "role": "Student"
        }

        self.tui.student_menu = Mock()
        self.tui.login()

        self.api.login.assert_called_once_with("utente", "password")
        self.api.get_current_user.assert_called_once()
        self.tui.student_menu.assert_called_once()
        self.assertEqual(self.tui.role, "Student")

    @patch("builtins.input", side_effect=["docente", "password"])
    @patch("builtins.print")
    def test_login_professor(self, mock_print, mock_input):
        self.api.get_current_user.return_value = {
            "username": "docente",
            "role": "Professor"
        }

        self.tui.professor_menu = Mock()
        self.tui.login()

        self.tui.professor_menu.assert_called_once()
        self.assertEqual(self.tui.role, "Professor")

    @patch("builtins.input", side_effect=["admin", "password"])
    @patch("builtins.print")
    def test_login_admin(self, mock_print, mock_input):
        self.api.get_current_user.return_value = {
            "username": "admin",
            "role": "Admin"
        }

        self.tui.admin_menu = Mock()
        self.tui.login()

        self.tui.admin_menu.assert_called_once()
        self.assertEqual(self.tui.role, "Admin")

    @patch("builtins.input", side_effect=["utente", "password"])
    @patch("builtins.print")
    def test_login_invalid_role(self, mock_print, mock_input):
        self.api.get_current_user.return_value = {
            "username": "utente",
            "role": "Unknown"
        }

        self.tui.login()

        mock_print.assert_any_call("Ruolo non riconosciuto.")

    @patch("builtins.input", side_effect=["utente", "password"])
    @patch("builtins.print")
    def test_login_error(self, mock_print, mock_input):
        self.api.login.side_effect = Exception("Errore API")

        self.tui.login()

        self.assertTrue(
            any("Errore durante il login" in str(call)
                for call in mock_print.call_args_list)
        )

    @patch("builtins.input", side_effect=["0"])
    @patch("builtins.print")
    def test_student_menu_logout(self, mock_print, mock_input):
        self.tui.student_menu()

    @patch("builtins.input", side_effect=["1", "0"])
    @patch("builtins.print")
    def test_student_get_professors(self, mock_print, mock_input):
        self.api.get_professors.return_value = {"results": []}
        self.tui.student_menu()
        self.api.get_professors.assert_called_once()

    @patch("builtins.input", side_effect=["2", "0"])
    @patch("builtins.print")
    def test_student_get_permissions(self, mock_print, mock_input):
        self.api.get_permissions.return_value = {"results": []}
        self.tui.student_menu()
        self.api.get_permissions.assert_called_once()

    @patch("builtins.input", side_effect=["3", "1", "Motivazione valida per contattare il docente", "0"])
    @patch("builtins.print")
    def test_student_request_permission(self, mock_print, mock_input):
        self.api.request_permission.return_value = {"id": 1}
        self.tui.student_menu()
        self.api.request_permission.assert_called_once()

    @patch("builtins.input", side_effect=["3", "1", "breve", "0"])
    @patch("builtins.print")
    def test_student_invalid_motivation(self, mock_print, mock_input):
        self.tui.student_menu()
        self.api.request_permission.assert_not_called()
        mock_print.assert_any_call(
            "La motivazione deve contenere da 20 a 500 caratteri."
        )

    @patch("builtins.input", side_effect=["4", "1", "0"])
    @patch("builtins.print")
    def test_student_call_unavailable(self, mock_print, mock_input):
        self.api.initiate_call.return_value = {
            "status": "error"
        }

        self.tui.student_menu()

        self.api.initiate_call.assert_called_once_with("1")
        mock_print.assert_any_call("Impossibile avviare la chiamata.")

    @patch("builtins.input", side_effect=["1", "0"])
    @patch("builtins.print")
    def test_professor_menu_view_requests(self, mock_print, mock_input):
        self.api.get_permissions.return_value = {"results": []}
        self.tui.professor_menu()
        self.api.get_permissions.assert_called_once()

    @patch("builtins.input", side_effect=["2", "1", "24", "0"])
    @patch("builtins.print")
    def test_professor_approve(self, mock_print, mock_input):
        self.api.approve_permission.return_value = {
            "state": "APPROVED"
        }

        self.tui.professor_menu()

        self.api.approve_permission.assert_called_once_with("1", 24)

    @patch("builtins.input", side_effect=["2", "1", "abc", "0"])
    @patch("builtins.print")
    def test_professor_invalid_hours(self, mock_print, mock_input):
        self.tui.professor_menu()
        self.api.approve_permission.assert_not_called()
        mock_print.assert_any_call("Inserisci un numero valido.")

    @patch("builtins.input", side_effect=["3", "1", "Motivo valido del rifiuto", "0"])
    @patch("builtins.print")
    def test_professor_reject(self, mock_print, mock_input):
        self.api.reject_permission.return_value = {
            "state": "REJECTED"
        }

        self.tui.professor_menu()

        self.api.reject_permission.assert_called_once_with(
            "1", "Motivo valido del rifiuto"
        )

    @patch("builtins.input", side_effect=["3", "1", "breve", "0"])
    @patch("builtins.print")
    def test_professor_invalid_rejection(self, mock_print, mock_input):
        self.tui.professor_menu()
        self.api.reject_permission.assert_not_called()

    @patch("builtins.input", side_effect=["4", "1", "0"])
    @patch("builtins.print")
    def test_professor_revoke(self, mock_print, mock_input):
        self.api.revoke_permission.return_value = {
            "state": "REVOKED"
        }

        self.tui.professor_menu()
        self.api.revoke_permission.assert_called_once_with("1")

    @patch("builtins.input", side_effect=["1", "1", "0"])
    @patch("builtins.print")
    def test_admin_menu(self, mock_print, mock_input):
        self.api.revoke_permission.return_value = {
            "state": "REVOKED"
        }

        self.tui.admin_menu()
        self.api.revoke_permission.assert_called_once_with("1")

    @patch("builtins.input", side_effect=["invalid", "0"])
    @patch("builtins.print")
    def test_admin_invalid_choice(self, mock_print, mock_input):
        self.tui.admin_menu()
        mock_print.assert_any_call("Scelta non valida.")

    @patch("builtins.print")
    def test_display(self, mock_print):
        self.tui.display({"id": 1})
        mock_print.assert_called_once()

    def test_call_timer(self):
        fake_stdin = Mock()
        fake_stdin.fileno.return_value = 0
        fake_stdin.read.return_value = "q"

        with patch("qontact_tui.ui.sys.stdin", fake_stdin):
            with patch("qontact_tui.ui.termios.tcgetattr", return_value=[]):
                with patch("qontact_tui.ui.termios.tcsetattr"):
                    with patch("qontact_tui.ui.tty.setcbreak"):
                        with patch("qontact_tui.ui.threading.Thread") as mock_thread:
                            with patch("qontact_tui.ui.time.sleep"):

                                def simulate_hangup():
                                    target = mock_thread.call_args.kwargs["target"]
                                    target()

                                mock_thread.return_value.start.side_effect = simulate_hangup

                                self.tui.call_timer()

                                mock_thread.return_value.start.assert_called_once()

    def test_call_timer_updates_duration(self):
        fake_stdin = Mock()
        fake_stdin.fileno.return_value = 0
        fake_stdin.read.return_value = "q"

        with patch("qontact_tui.ui.sys.stdin", fake_stdin):
            with patch("qontact_tui.ui.termios.tcgetattr", return_value=[]):
                with patch("qontact_tui.ui.termios.tcsetattr"):
                    with patch("qontact_tui.ui.tty.setcbreak"):
                        with patch("qontact_tui.ui.threading.Thread") as mock_thread:
                            with patch(
                                "qontact_tui.ui.time.monotonic",
                                side_effect=[100.0, 102.0]
                            ):
                                with patch(
                                    "qontact_tui.ui.time.sleep"
                                ) as mock_sleep:
                                    mock_sleep.side_effect = (
                                        lambda seconds:
                                        mock_thread.call_args.kwargs["target"]()
                                    )

                                    self.tui.call_timer()

        mock_sleep.assert_called_once_with(1)
        
if __name__ == "__main__":
    unittest.main()
