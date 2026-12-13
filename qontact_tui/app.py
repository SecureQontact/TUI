import getpass


from qontact_tui import api
from qontact_tui.domain import (
    validate_registration,
    EntityId,
    Motivation,
    Hours,
    validate_rejection_reason,
)
from qontact_tui.menu import Menu, Description, Entry


class App:
    def __init__(self) -> None:

        #token from login
        self.__key = None

        self.__menu = (Menu.Builder(Description('Qontact'))
                       .with_entry(Entry.create('1', 'Login', on_selected=lambda: self.__login()))
                       .with_entry(Entry.create('2', 'Register', on_selected=lambda: self.__register()))
                       .with_entry(Entry.create('0', 'Exit', on_selected=lambda: print('Bye!'), is_exit=True))
                       .build())

    def __register(self) -> None:
        username = input('Username: ').strip()
        email = input('University email: ').strip()
        password1 = getpass.getpass('Password: ')
        password2 = getpass.getpass('Confirm password: ')
        first_name = input('First name: ').strip()
        last_name = input('Last name: ').strip()

        if not validate_registration(
            username, email, password1, password2, first_name, last_name
        ):
            print('Invalid registration data. Please, try again.')
            return

        try:
            result = api.register(
                username, email, password1, password2, first_name, last_name
            )
        except api.ApiUnavailable:
            print('Server not reachable. Please, try again later.')
            return

        if result is None:
            print('Registration failed. Please, try again.')
            return

        print('Registration successful.')
                
    def __login(self) -> None:

       #make login and get token
        username = input('Username : ').strip()
        password = getpass.getpass('Password: ')
        print('Connecting to the server...')
        try:  # new: server down / timeout is a different error from wrong credentials
            token = api.login(username, password)
        except api.ApiUnavailable:  # new
            print('Server not reachable. Please, try again later.')  # new
            return  # new
        if token is None:
            print('Login failed. Please, try again.')
            return
        self.__key = token

        #get usr by using token
        try:
            user = api.current_user(self.__key)
        except api.ApiUnavailable:
            print('Server not reachable. Please, try again later.')
            self.__key = None
            return
        if user is None:
            print('Login failed. Please, try again.')
            self.__key = None
            return
        print(f"Welcome {user['first_name']} {user['last_name']} ({user['role']})")

        #get specific menu
        if user['role'] == 'Student':
            self.__student_menu().run()
        elif user['role'] == 'Professor':
            self.__professor_menu().run()
        else:
            print('This account cannot use the TUI.')
        self.__logout()




    def run(self) -> None:
        self.__menu.run()

    def __new_request(self) -> None:
        try:
            professor_id = EntityId(
                int(input('Professor ID: ').strip())
            )
            motivation = Motivation(
                input('Motivation: ').strip()
            )
        except (ValueError, TypeError):
            print('Invalid professor ID or motivation. Please, try again.')
            return

        try:
            result = api.create_request(
                self.__key,
                professor_id.value,
                motivation.value
            )
        except api.ApiUnavailable:
            print('Server not reachable. Please, try again later.')
            return

        if result is None:
            print('Request creation failed. Please, try again.')
            return

        print('Request created successfully.')

    def __my_requests(self) -> None:
        try:
            requests_list = api.my_requests(self.__key)
        except api.ApiUnavailable:
            print('Server not reachable. Please, try again later.')
            return

        if requests_list is None:
            print('Unable to load your requests. Please, try again.')
            return

        if not requests_list:
            print('You have no requests.')
            return

        print('Your requests:')
        for request in requests_list:
            print(request)

    def __received_requests(self) -> None:
        try:
            requests_list = api.received_requests(self.__key)
        except api.ApiUnavailable:
            print('Server not reachable. Please, try again later.')
            return

        if requests_list is None:
            print('Unable to load received requests. Please, try again.')
            return

        if not requests_list:
            print('You have no received requests.')
            return

        print('Received requests:')
        for request in requests_list:
            print(request)

    def __start_call(self) -> None:
        try:
            request_id = EntityId(
                int(input('Request ID: ').strip())
            )
        except (ValueError, TypeError):
            print('Invalid request ID. Please, try again.')
            return

        try:
            result = api.initiate_call(
                self.__key,
                request_id.value
            )
        except api.ApiUnavailable:
            print('Server not reachable. Please, try again later.')
            return

        if result is None:
            print('Unable to start the call. Please, try again.')
            return

        print('Call started successfully.')

    def __student_menu(self) -> Menu:
        return (Menu.Builder(Description('Student'))
                .with_entry(Entry.create('1', 'List of professors', on_selected=lambda: self.__professor_list()))
                .with_entry(Entry.create('2', 'New request', on_selected=lambda: self.__new_request()))
                .with_entry(Entry.create('3', 'My requests', on_selected=lambda: self.__my_requests()))
                .with_entry(Entry.create('4', 'Start call', on_selected=lambda: self.__start_call()))
                .with_entry(Entry.create('0', 'Logout', is_exit=True))
                .build())

    def __approve_request(self) -> None:
        try:
            request_id = EntityId(int(input('Request ID: ').strip()))
            hours = Hours(int(input('Permission hours: ').strip()))
        except (ValueError, TypeError):
            print('Invalid request ID or hours. Please, try again.')
            return

        try:
            result = api.approve_request(
                self.__key,
                request_id.value,
                hours.value
            )
        except api.ApiUnavailable:
            print('Server not reachable. Please, try again later.')
            return

        if result is None:
            print('Request approval failed. Please, try again.')
            return

        print('Request approved successfully.')

    def __reject_request(self) -> None:
        try:
            request_id = EntityId(int(input('Request ID: ').strip()))
            reason = input('Rejection reason: ').strip()

            if not validate_rejection_reason(reason):
                print('Invalid request ID or rejection reason. Please, try again.')
                return
                
        except (ValueError, TypeError):
            print('Invalid request ID or rejection reason. Please, try again.')
            return

        try:
            result = api.reject_request(
                self.__key,
                request_id.value,
                reason
            )
        except api.ApiUnavailable:
            print('Server not reachable. Please, try again later.')
            return

        if result is None:
            print('Request rejection failed. Please, try again.')
            return

        print('Request rejected successfully.')

    def __revoke_request(self) -> None:
        try:
            request_id = EntityId(int(input('Request ID: ').strip()))
        except (ValueError, TypeError):
            print('Invalid request ID. Please, try again.')
            return

        try:
            result = api.revoke_request(
                self.__key,
                request_id.value
            )
        except api.ApiUnavailable:
            print('Server not reachable. Please, try again later.')
            return

        if result is None:
            print('Request revocation failed. Please, try again.')
            return

        print('Request revoked successfully.')

    def __professor_menu(self) -> Menu:
        return (Menu.Builder(Description('Professor'))
                .with_entry(
                    Entry.create(
                        '1',
                        'Received requests',
                        on_selected=lambda: self.__received_requests()
                    )
                )
                .with_entry(Entry.create('2', 'Approve', on_selected=lambda: self.__approve_request()))
                .with_entry(Entry.create('3', 'Reject', on_selected=lambda: self.__reject_request()))
                .with_entry(Entry.create('4', 'Revoke', on_selected=lambda: self.__revoke_request()))
                .with_entry(Entry.create('0', 'Logout', is_exit=True))
                .build())


    def __logout(self) -> None:
        try:
            result = api.logout(self.__key)
        except api.ApiUnavailable:
            print('Server not reachable. Please, try again later.')
            self.__key = None
            return
    
        self.__key = None
    
        if result is None:
            print('Logout failed. Please, try again.')
            return
    
        print('Logged out.')
    
    
    def __professor_list(self) -> None:
        try:
            professors = api.professor_list(self.__key)
        except api.ApiUnavailable:
            print('Server not reachable. Please, try again later.')
            return
        if professors is None:
            print('Unable to load the professors. Please, try again.')
            return
        if not professors:
            print('No professors found.')
            return
        fmt = '%4s  %-20s %-20s %-20s'
        print('-' * 70)
        print(fmt % ('ID', 'USERNAME', 'FIRST NAME', 'LAST NAME'))
        print('-' * 70)
        for p in professors:
            print(fmt % (p['id'], p['username'], p['first_name'], p['last_name']))
        print('-' * 70)
