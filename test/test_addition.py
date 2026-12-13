import unittest

from fastapi.testclient import TestClient

from app.main import app


class AdditionApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.client = TestClient(app)

    def test_adds_two_numbers(self) -> None:
        response = self.client.post("/add", json={"a": 5, "b": 3})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"result": 8.0})

    def test_adds_negative_numbers(self) -> None:
        response = self.client.post("/add", json={"a": -4, "b": 1.5})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"result": -2.5})

    def test_rejects_missing_operand(self) -> None:
        response = self.client.post("/add", json={"a": 5})

        self.assertEqual(response.status_code, 422)


if __name__ == "__main__":
    unittest.main()
