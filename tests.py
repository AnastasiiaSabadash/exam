import unittest
from app import app, calc_sum


class TestProg(unittest.TestCase):
    def test_calc(self):
        self.assertEqual(calc_sum(5), 30)

    def test_home(self):
        resp = app.test_client().get("/")
        self.assertEqual(resp.status_code, 200)
        self.assertIn("30", resp.get_data(as_text=True))


if __name__ == "__main__":
    unittest.main()