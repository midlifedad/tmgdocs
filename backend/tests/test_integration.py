"""Integration tests for proxy connectivity and auth flow.

Verifies health endpoint and auth/me endpoint work correctly,
reusing the conftest fixtures from plan 01-02.
"""


class TestHealthEndpoint:
    """Integration tests for the /api/health endpoint."""

    def test_health_returns_healthy(self, client):
        """Health endpoint returns status healthy with version."""
        response = client.get("/api/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["version"] == "0.1.0"

    def test_health_response_format(self, client):
        """Health response contains exactly the expected keys."""
        response = client.get("/api/health")
        data = response.json()
        assert set(data.keys()) == {"status", "version"}


class TestAuthMeIntegration:
    """Integration tests for the /api/auth/me endpoint."""

    def test_unauthenticated_returns_401(self, client):
        """Request without X-User-Email header returns 401."""
        response = client.get("/api/auth/me")
        assert response.status_code == 401
        assert response.json()["detail"] == "Not authenticated"

    def test_valid_themany_email_creates_user(self, client):
        """Valid themany.com email auto-creates user and returns 200."""
        response = client.get(
            "/api/auth/me",
            headers={"X-User-Email": "integration@themany.com"},
        )
        assert response.status_code == 200
        data = response.json()
        assert data["email"] == "integration@themany.com"
        assert data["name"] == "integration"
        assert data["id"] is not None

    def test_case_insensitive_email_lookup(self, client):
        """Email lookup is case-insensitive -- mixed case returns same user."""
        # Create with lowercase
        r1 = client.get(
            "/api/auth/me",
            headers={"X-User-Email": "casetest@themany.com"},
        )
        # Fetch with uppercase
        r2 = client.get(
            "/api/auth/me",
            headers={"X-User-Email": "CASETEST@THEMANY.COM"},
        )
        assert r1.json()["id"] == r2.json()["id"]

    def test_logout_returns_ok(self, client):
        """POST /api/auth/logout returns ok status."""
        response = client.post("/api/auth/logout")
        assert response.status_code == 200
        assert response.json()["status"] == "ok"
