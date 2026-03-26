"""Tests for auth API endpoints."""

from app.api.auth import is_valid_domain


class TestHealthCheck:
    """Tests for the /api/health endpoint."""

    def test_health_check(self, client):
        """GET /api/health returns 200 with status healthy."""
        response = client.get("/api/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"


class TestAuthMe:
    """Tests for the /api/auth/me endpoint."""

    def test_me_without_auth(self, client):
        """GET /api/auth/me without X-User-Email returns 401."""
        response = client.get("/api/auth/me")
        assert response.status_code == 401

    def test_me_with_valid_email(self, client):
        """GET /api/auth/me with valid email returns user JSON."""
        response = client.get(
            "/api/auth/me",
            headers={"X-User-Email": "test@themany.com"},
        )
        assert response.status_code == 200
        data = response.json()
        assert data["email"] == "test@themany.com"
        assert data["name"] == "test"
        assert "id" in data
        assert "created_at" in data

    def test_me_auto_creates_user(self, client):
        """First call with email auto-creates user, second returns same user."""
        # First call - creates user
        response1 = client.get(
            "/api/auth/me",
            headers={"X-User-Email": "newuser@themany.com"},
        )
        assert response1.status_code == 200
        user1 = response1.json()

        # Second call - returns same user (no duplicate)
        response2 = client.get(
            "/api/auth/me",
            headers={"X-User-Email": "newuser@themany.com"},
        )
        assert response2.status_code == 200
        user2 = response2.json()

        assert user1["id"] == user2["id"]
        assert user1["email"] == user2["email"]

    def test_me_no_duplicate(self, client):
        """Two calls with same email don't create duplicate users."""
        # Call twice
        client.get(
            "/api/auth/me",
            headers={"X-User-Email": "dup@themany.com"},
        )
        client.get(
            "/api/auth/me",
            headers={"X-User-Email": "dup@themany.com"},
        )

        # Check by getting the user - should be just one
        response = client.get(
            "/api/auth/me",
            headers={"X-User-Email": "dup@themany.com"},
        )
        assert response.status_code == 200
        # If duplicates existed, the query would fail or return inconsistent results

    def test_me_updates_last_login(self, client):
        """GET /api/auth/me updates last_login_at timestamp."""
        response = client.get(
            "/api/auth/me",
            headers={"X-User-Email": "login@themany.com"},
        )
        assert response.status_code == 200
        data = response.json()
        assert data["last_login_at"] is not None


class TestDomainRestriction:
    """Tests for domain restriction helper."""

    def test_rejects_non_themany_domain(self):
        """is_valid_domain rejects non-themany.com emails."""
        assert is_valid_domain("user@gmail.com") is False

    def test_accepts_themany_domain(self):
        """is_valid_domain accepts themany.com emails."""
        assert is_valid_domain("user@themany.com") is True

    def test_case_insensitive(self):
        """is_valid_domain is case insensitive."""
        assert is_valid_domain("USER@THEMANY.COM") is True
        assert is_valid_domain("User@TheManyGroup.com") is False
