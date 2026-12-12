import requests


class ApiClient:
    """Client per comunicare con il backend Django REST."""

    def __init__(self, base_url="http://127.0.0.1:8000"):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.token = None

    def _request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}{endpoint}"

        if self.token:
            self.session.headers.update({
                "Authorization": f"Token {self.token}"
            })

        response = self.session.request(
            method,
            url,
            timeout=10,
            **kwargs
        )

        response.raise_for_status()

        if response.content:
            return response.json()

        return None

    def login(self, username, password):
        data = self._request(
            "POST",
            "/api/v1/auth/login/",
            json={
                "username": username,
                "password": password
            }
        )

        self.token = data.get("key") or data.get("token")
        return data

    def get_current_user(self):
        return self._request(
            "GET",
            "/api/v1/users/me/"
        )

    def get_professors(self):
        return self._request(
            "GET",
            "/api/v1/professor/"
        )

    def get_permissions(self):
        return self._request(
            "GET",
            "/api/v1/requests/mine/"
        )

    def request_permission(self, professor_id, motivation):
        return self._request(
            "POST",
            "/api/v1/requests/",
            json={
                "professor": professor_id,
                "motivation": motivation
            }
        )

    def approve_permission(self, permission_id, hours):
        return self._request(
            "POST",
            f"/api/v1/requests/{permission_id}/approve/",
            json={"hours": hours}
        )

    def reject_permission(self, permission_id, reason):
        return self._request(
            "POST",
            f"/api/v1/requests/{permission_id}/reject/",
            json={"reason": reason}
        )

    def revoke_permission(self, permission_id):
        return self._request(
            "POST",
            f"/api/v1/requests/{permission_id}/revoke/"
        )

    def initiate_call(self, permission_id):
        return self._request(
            "POST",
            f"/api/v1/calls/{permission_id}/initiate/"
        )
      
    def logout(self):
        try:
            return self._request(
                "POST",
                "/api/v1/auth/logout/"
            )
        finally:
            self.token = None
            self.session.headers.pop("Authorization", None)
