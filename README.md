# Qontact – Terminal User Interface (TUI)

**TUI of Secure Software Design**

## Project Overview

Qontact is a secure contact management application developed as part of the Secure Software Design project.

This repository contains the Python-based Terminal User Interface (TUI), which communicates with the Django REST backend through HTTP requests.

The application provides role-based access for Students and Professors.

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

### Professor
- View incoming permission requests.
- Approve requests by specifying a duration.
- Reject requests with a reason.
- Revoke existing permissions.

## Project Structure

```text
TUI/
├── qontact_tui/
│   ├── __init__.py
│   ├── __main__.py
│   ├── api.py
│   ├── app.py
│   ├── domain.py
│   ├── menu.py
│   └── validation/
│       ├── __init__.py
│       └── dataclasses.py
├── tests/
│   ├── __init__.py
│   └── qontact_tui/
│       ├── __init__.py
│       ├── test_api.py
│       ├── test_app.py
│       ├── test_domain.py
│       ├── test_main.py
│       ├── test_menu.py
│       └── validation/
│           ├── __init__.py
│           └── test_dataclasses.py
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
- valid8
- typeguard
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
pip install -r requirements.txt pytest-cov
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
python -m qontact_tui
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

- **129 tests passed**
- **0 tests failed**
- **99% total code coverage**

The project uses GitHub Actions to automatically execute the test suite and enforce a minimum coverage threshold of 90%.

## Continuous Integration

The GitHub Actions workflow is located at:

```text
.github/workflows/main.yml
```

It automatically runs when changes are pushed to, or pull requests target, the `main` and `feature/tui-integration` branches.

The workflow installs the required dependencies, executes the automated tests and checks that total code coverage is at least 90%.

## Limitations

The protected call is simulated by the backend: the TUI only asks the backend to start it and shows the result. It does not implement real audio communication.

The TUI shows only the first page (20 items) of each list returned by the backend.

## Contributors

Developed as part of the Secure Software Design project.
