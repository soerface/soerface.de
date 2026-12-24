from unittest import TestCase

from app import app


class TestApp(TestCase):

    def setUp(self) -> None:
        app.testing = True

    def test_index(self):
        with app.test_client() as client:
            res = client.get("/")
            self.assertEqual(200, res.status_code)

    def test_about(self):
        with app.test_client() as client:
            res = client.get("/about/")
            self.assertEqual(404, res.status_code)

    def test_raumlicht_privacy_policy(self):
        with app.test_client() as client:
            res = client.get("/raumlicht/privacy/")
            self.assertEqual(200, res.status_code)
            body = res.get_data(as_text=True)
            self.assertIn("Datenschutzerklärung", body)
            self.assertIn("Privacy policy", body)
            self.assertIn('id="english"', body)
            self.assertIn("support@soerface.de", body)
