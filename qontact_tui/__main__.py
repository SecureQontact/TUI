from qontact_tui.menu import Menu, Description, Entry


def main(name: str):
    if name == '__main__':
        menu=(Menu.Builder(Description('Qontact'))
              .with_entry(Entry.create('1', 'Login'))
              .with_entry(Entry.create('4', 'QUIT',is_exit=True))
              .build())
        # menu._add_entry(Entry.create('5', 'Quit',is_exit=True),"test")
        menu.run()



main(__name__)
