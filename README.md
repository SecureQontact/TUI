# Qontact – Terminal User Interface (TUI)

**TUI of Secure Software Design**

## Project Overview

Qontact is a secure contact management application developed as part of the Secure Software Design project.

This repository contains the Python-based Terminal User Interface (TUI), which communicates with the Django REST backend through HTTP requests.

The application provides role-based access for Students, Professors and Administrators.

## Features

### Authentication
- Login using username and password.
- User registration.
- Token-based authentication.
- Automatic role detection after login.
- Logout.

### Student
- View the list of available professors.
- View personal contact permission requests.
- Submit a contact permission request.
- Initiate a protected call when an active permission is available.
- Display a call timer during the simulated call.
- End the simulated call by pressing Q.

### Professor
- View incoming permission requests.
- Approve requests by specifying a duration.
- Reject requests with a reason.
- Revoke existing permissions.

### Administrator
- Revoke contact permissions.

## Project Structure

```text
TUI/
├── qontact_tui/
│   ├── __init__.py
│   ├── api.py
│   ├── api_client.py
│   ├── app.py
│   ├── domain.py
│   ├── main.py
│   ├── menu.py
│   ├── ui.py
│   └── validation/
│       ├── __init__.py
│       └── dataclasses.py
├── tests/
│   ├── qontact_tui/
│   │   ├── __init__.py
│   │   ├── test_api.py
│   │   ├── test_app.py
│   │   ├── test_domain.py
│   │   └── test_menu.py
│   ├── __init__.py
│   ├── test_api_client.py
│   ├── test_main.py
│   └── test_ui.py
├── .github/
│   └── workflows/
│       └── main.yml
├── .gitignore
├── README.md
└── requirements.txt
```

## Technologies

- Python 3.11
- Requests
- Django REST Framework (backend API)
- Pytest
- Pytest-Cov
- GitHub Actions

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd TUI
```

Install the dependencies:

```bash
pip install requests pytest pytest-cov
```

## Backend Configuration

The TUI requires the Django REST backend to be running.

The API base URL can be configured through the `QONTACT_API_URL` environment variable.

By default, the application uses:

```text
http://localhost:8000/api/v1
```

The backend must be available before starting the application.

## Running the Application

Start the TUI from the repository root:

```bash
python -m qontact_tui.main
```

## Running Tests

Execute the test suite:

```bash
pytest
```

Run tests with coverage:

```bash
pytest --cov=qontact_tui --cov-report=term-missing
```

## Test Results

Latest verified automated test results:

- **164 tests passed**
- **0 tests failed**
- **94.50% total code coverage**

The project uses GitHub Actions to automatically execute the test suite and enforce a minimum coverage threshold of 90%.

## Continuous Integration

The GitHub Actions workflow is located at:

```text
.github/workflows/main.yml
```

It automatically runs when changes are pushed to, or pull requests target, the `feature/tui-integration` branch.

The workflow installs the required dependencies, executes the automated tests and checks that total code coverage is at least 90%.

## Limitations

The protected call functionality is simulated by the backend. The TUI displays the call status and a timer; it does not implement real audio communication.

The administrator interface currently provides permission revocation but does not include a dedicated permission listing.

## Contributors

Developed as part of the Secure Software Design project.
