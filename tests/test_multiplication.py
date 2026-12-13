import unittest

from fastapi.testclient import TestClient

from app.main import app


class MultiplicationApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.client = TestClient(app)

    def test_multiplies_two_numbers(self) -> None:
        response = self.client.post("/multiply", json={"a": 6, "b": 7})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"result": 42.0})

    def test_multiplies_negative_number(self) -> None:
        response = self.client.post("/multiply", json={"a": -2, "b": 3})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"result": -6.0})


if __name__ == "__main__":
    unittest.main()
