import os
from typing import Optional

import requests


API_SERVER = os.environ.get(
    "QONTACT_API_URL",
    "http://localhost:8000/api/v1"
)


class ApiUnavailable(Exception):
    """Raised when the API server cannot be reached."""


def _request(
    method: str,
    endpoint: str,
    key: Optional[str] = None,
    data: Optional[dict] = None
) -> Optional[dict]:

    headers = {}

    if key:
        headers["Authorization"] = f"Token {key}"

    url = f"{API_SERVER}{endpoint}"

    try:
        if method == "GET":
            response = requests.get(
                url=url,
                headers=headers,
                timeout=10
            )
        elif method == "POST":
            response = requests.post(
                url=url,
                json=data,
                headers=headers,
                timeout=10
            )
        else:
            raise ValueError("Unsupported HTTP method.")

    except requests.RequestException as error:
        raise ApiUnavailable() from error

    if response.status_code not in (200, 201):
        return None

    if response.content:
        return response.json()

    return {}


def login(username: str, password: str) -> Optional[str]:
    result = _request(
        "POST",
        "/auth/login/",
        data={
            "username": username,
            "password": password
        }
    )

    if result is None:
        return None

    return result.get("key")


def current_user(key: str) -> Optional[dict]:
    return _request(
        "GET",
        "/users/me/",
        key=key
    )


def logout(key: str) -> Optional[dict]:
    return _request(
        "POST",
        "/auth/logout/",
        key=key
    )


def register(
    username: str,
    email: str,
    password1: str,
    password2: str,
    first_name: str,
    last_name: str
) -> Optional[dict]:

    return _request(
        "POST",
        "/auth/registration/",
        data={
            "username": username,
            "email": email,
            "password1": password1,
            "password2": password2,
            "first_name": first_name,
            "last_name": last_name
        }
    )


def professor_list(key: str) -> Optional[list]:
    result = _request(
        "GET",
        "/professor/",
        key=key
    )

    if result is None:
        return None

    return result.get("results", [])


def create_request(
    key: str,
    professor_id: int,
    motivation: str
) -> Optional[dict]:

    return _request(
        "POST",
        "/requests/",
        key=key,
        data={
            "professor": professor_id,
            "motivation": motivation
        }
    )


def my_requests(key: str) -> Optional[list]:
    result = _request(
        "GET",
        "/requests/mine/",
        key=key
    )

    if result is None:
        return None

    return result.get("results", [])


def received_requests(key: str) -> Optional[list]:
    result = _request(
        "GET",
        "/requests/",
        key=key
    )

    if result is None:
        return None

    return result.get("results", [])


def initiate_call(
    key: str,
    request_id: int
) -> Optional[dict]:

    return _request(
        "POST",
        f"/calls/{request_id}/initiate/",
        key=key
    )


def approve_request(
    key: str,
    request_id: int,
    hours: int
) -> Optional[dict]:

    return _request(
        "POST",
        f"/requests/{request_id}/approve/",
        key=key,
        data={"hours": hours}
    )


def reject_request(
    key: str,
    request_id: int,
    reason: str
) -> Optional[dict]:

    return _request(
        "POST",
        f"/requests/{request_id}/reject/",
        key=key,
        data={"reason": reason}
    )


def revoke_request(
    key: str,
    request_id: int
) -> Optional[dict]:

    return _request(
        "POST",
        f"/requests/{request_id}/revoke/",
        key=key
    )
