import unittest

from app import app


class HomeTest(unittest.TestCase):
    def test_home(self):
        res = app.test_client().get("/")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.data, b"Hello DevOps!")


if __name__ == "__main__":
    unittest.main()
