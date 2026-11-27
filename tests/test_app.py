"""Startup and authentication smoke tests using an isolated SQLite database."""
import os
import unittest
from unittest.mock import patch

os.environ["DATABASE_URL"] = "sqlite:///:memory:"
os.environ["SECRET_KEY"] = "test-only-session-secret"
os.environ["ADMIN_PASSWORD"] = "test-only-password-123"
os.environ["SESSION_COOKIE_SECURE"] = "false"

from app import app, db, init_db
from models.user import User


class ApplicationTests(unittest.TestCase):
    def setUp(self):
        app.config.update(TESTING=True)
        self.context = app.app_context()
        self.context.push()
        db.create_all()
        self.client = app.test_client()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.context.pop()

    def test_initial_admin_password_is_hashed_and_bootstrap_is_idempotent(self):
        init_db()
        init_db()
        user = User.query.filter_by(kullanici_adi="admin").one()
        self.assertTrue(user.check_password("test-only-password-123"))
        self.assertNotEqual(user.sifre_hash, "test-only-password-123")
        self.assertEqual(User.query.count(), 1)

    def test_bootstrap_rejects_a_missing_password(self):
        with patch.dict(os.environ, {"ADMIN_PASSWORD": ""}):
            with self.assertRaises(RuntimeError):
                init_db()
        self.assertEqual(User.query.count(), 0)

    def test_bootstrap_rejects_a_short_password(self):
        with patch.dict(os.environ, {"ADMIN_PASSWORD": "short"}):
            with self.assertRaises(RuntimeError):
                init_db()

    def test_signed_out_home_redirects_to_login(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.headers["Location"].endswith("/auth/login"))

    def test_login_page_loads_without_publishing_demo_password(self):
        response = self.client.get("/auth/login")
        self.assertEqual(response.status_code, 200)
        self.assertNotIn(b"admin123", response.data)

    def test_protected_admin_page_requires_login(self):
        response = self.client.get("/admin")
        self.assertIn(response.status_code, (301, 302, 308))

    def test_unknown_page_returns_404(self):
        self.assertEqual(self.client.get("/missing-page").status_code, 404)

    def test_logo_alias_uses_the_shared_static_asset(self):
        response = self.client.get("/kostu.png")
        try:
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.mimetype, "image/png")
        finally:
            response.close()


if __name__ == "__main__":
    unittest.main()
