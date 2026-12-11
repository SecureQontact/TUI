import os
from typing import Optional, List

import requests

API_SERVER = os.environ.get('QONTACT_API_URL', 'http://localhost:8000/api/v1')

# raised when the back-end cannot be reached (server down, timeout, network error).
# Wrong credentials are NOT an ApiUnavailable: login returns None in that case.
class ApiUnavailable(Exception):
    pass


def login(username: str, password: str) -> Optional[str]:
    try:
        res = requests.post(url=f'{API_SERVER}/auth/login/',
                            json={'username': username, 'password': password},
                            timeout=10)
    except requests.RequestException as error:  #  catches ConnectionError, Timeout, ...
        raise ApiUnavailable() from error  #  was 'return None' (same result as wrong credentials)
    if res.status_code != 200:
        return None
    return res.json()['key']


def current_user(key: str) -> Optional[dict]:
    try:
        res = requests.get(url=f'{API_SERVER}/auth/user/',
                           headers={'Authorization': f'Token {key}'},
                           timeout=10)
    except requests.RequestException as error:
        raise ApiUnavailable() from error
    if res.status_code != 200:
        return None
    return res.json()

def professor_list(key: str) -> Optional[List[dict]]:
    try:
        res = requests.get(url=f'{API_SERVER}/professor/',
                           headers={'Authorization': f'Token {key}'},
                           timeout=10)
    except requests.RequestException as error:
        raise ApiUnavailable() from error
    if res.status_code != 200:
        return None
    return res.json()['results']