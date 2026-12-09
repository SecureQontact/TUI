from qontact_tui.api_client import ApiClient
from qontact_tui.ui import TUI


def main():
    api = ApiClient()
    app = TUI(api)
    app.start()


if __name__ == "__main__":
    main()
