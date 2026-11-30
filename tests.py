import unittest
import app as tested_app


class FlaskAppTests(unittest.TestCase):

    def setUp(self):
        self.app = tested_app.app.test_client()

    def test_hello_world(self):
        response = self.app.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(
            b"Hello world!",
            response.data,
        )


if __name__ == "__main__":
    unittest.main()