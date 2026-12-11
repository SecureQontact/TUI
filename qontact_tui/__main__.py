from qontact_tui.app import App
from qontact_tui.menu import Menu, Description, Entry


def main(name: str):
    if name == '__main__':
        app = App()
        app.run()



main(__name__)
