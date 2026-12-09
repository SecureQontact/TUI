import json
import time
import threading

import os
import sys

if os.name == "nt":
    import msvcrt
else:
    import tty
    import termios

class TUI:
    def __init__(self, api):
        self.api = api
        self.username = None
        self.role = None

    def display(self, data):
        """Visualizza i dati restituiti dall'API."""
        print(json.dumps(data, indent=4, default=str))

    def call_timer(self):
        print("\n===== CHIAMATA PROTETTA =====")
        print("Chiamata in corso...")
        print("Premi Q per riagganciare.")

        start_time = time.monotonic()
        stop_event = threading.Event()

        def wait_for_hangup():
            if os.name == "nt":
                # Lettura immediata del tasto su Windows
                while True:
                    key = msvcrt.getch().decode(
                        errors="ignore"
                    ).lower()

                    if key == "q":
                        stop_event.set()
                        break

            else:
                # Lettura immediata del tasto su Linux/macOS
                fd = sys.stdin.fileno()
                old_settings = termios.tcgetattr(fd)

                try:
                    tty.setcbreak(fd)

                    while True:
                        key = sys.stdin.read(1).lower()

                        if key == "q":
                            stop_event.set()
                            break

                finally:
                    termios.tcsetattr(
                        fd,
                        termios.TCSADRAIN,
                        old_settings
                    )

        input_thread = threading.Thread(
            target=wait_for_hangup,
            daemon=True
        )
        input_thread.start()

        while not stop_event.is_set():
            elapsed = int(time.monotonic() - start_time)
            minutes = elapsed // 60
            seconds = elapsed % 60

            print(
                f"\rDurata chiamata: {minutes:02d}:{seconds:02d}",
                end="",
                flush=True
            )

            time.sleep(1)

        print("\nChiamata terminata.")
    

    def start(self):
        while True:
            print("\n===== QONTACT TUI =====")
            print("1. Login")
            print("0. Esci")

            choice = input("Scelta: ")

            if choice == "1":
                self.login()
            elif choice == "0":
                print("Arrivederci!")
                break
            else:
                print("Scelta non valida.")

    def login(self):
        username = input("Username: ")
        password = input("Password: ")

        try:
            self.api.login(username, password)

            user_data = self.api.get_current_user()

            self.username = user_data.get("username")
            self.role = user_data.get("role")

            print(f"\nLogin effettuato! Benvenuto {self.username}.")
            print(f"Ruolo: {self.role}")

            if self.role == "Student":
                self.student_menu()
            elif self.role == "Professor":
                self.professor_menu()
            elif self.role == "Admin":
                self.admin_menu()
            else:
                print("Ruolo non riconosciuto.")

        except Exception as error:
            print(f"Errore durante il login: {error}")

    def student_menu(self):
        while True:
            print("\n===== MENU STUDENTE =====")
            print("1. Cerca docenti")
            print("2. Visualizza richieste")
            print("3. Richiedi permesso")
            print("4. Avvia chiamata protetta")
            print("0. Logout")

            choice = input("Scelta: ")

            try:
                if choice == "1":
                    self.display(self.api.get_professors())

                elif choice == "2":
                    self.display(self.api.get_permissions())

                elif choice == "3":
                    professor_id = input("ID docente: ")
                    motivation = input("Motivazione: ")

                    if not 20 <= len(motivation.strip()) <= 500:
                        print("La motivazione deve contenere da 20 a 500 caratteri.")
                        continue

                    result = self.api.request_permission(
                        professor_id,
                        motivation
                    )
                    self.display(result)

                elif choice == "4":
                    permission_id = input("ID permesso: ")
                    result = self.api.initiate_call(permission_id)

                    if result and result.get("status") == "call connected":
                        print(result.get("message", "Chiamata connessa."))
                        self.call_timer()
                    else:
                        print("Impossibile avviare la chiamata.")

                elif choice == "0":
                    break

                else:
                    print("Scelta non valida.")

            except Exception as error:
                print(f"Errore: {error}")

    def professor_menu(self):
        while True:
            print("\n===== MENU DOCENTE =====")
            print("1. Visualizza richieste")
            print("2. Approva richiesta")
            print("3. Rifiuta richiesta")
            print("4. Revoca permesso")
            print("0. Logout")

            choice = input("Scelta: ")

            try:
                if choice == "1":
                    self.display(self.api.get_permissions())

                elif choice == "2":
                    permission_id = input("ID richiesta: ")
                    hours = input("Durata del permesso in ore (1-168): ")

                    try:
                        hours = int(hours)
                    except ValueError:
                        print("Inserisci un numero valido.")
                        continue

                    if not 1 <= hours <= 168:
                        print("Le ore devono essere comprese tra 1 e 168.")
                        continue

                    result = self.api.approve_permission(
                        permission_id,
                        hours
                    )
                    self.display(result)

                elif choice == "3":
                    permission_id = input("ID richiesta: ")
                    reason = input("Motivo del rifiuto: ")

                    if not 10 <= len(reason.strip()) <= 500:
                        print("Il motivo deve contenere da 10 a 500 caratteri.")
                        continue

                    result = self.api.reject_permission(
                        permission_id,
                        reason
                    )
                    self.display(result)

                elif choice == "4":
                    permission_id = input("ID permesso: ")
                    self.display(
                        self.api.revoke_permission(permission_id)
                    )

                elif choice == "0":
                    break

                else:
                    print("Scelta non valida.")

            except Exception as error:
                print(f"Errore: {error}")

    def admin_menu(self):
        while True:
            print("\n===== MENU AMMINISTRATORE =====")
            print("1. Revoca permesso")
            print("0. Logout")

            choice = input("Scelta: ")

            try:
                if choice == "1":
                    permission_id = input("ID permesso: ")
                    self.display(
                        self.api.revoke_permission(permission_id)
                    )

                elif choice == "0":
                    break

                else:
                    print("Scelta non valida.")

            except Exception as error:
                print(f"Errore: {error}")
