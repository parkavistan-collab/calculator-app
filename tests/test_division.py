import unittest

from fastapi.testclient import TestClient

from app.main import app


class DivisionApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.client = TestClient(app)

    def test_divides_two_numbers(self) -> None:
        response = self.client.post("/divide", json={"a": 10, "b": 2})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"result": 5.0})

    def test_rejects_zero_divisor(self) -> None:
        response = self.client.post("/divide", json={"a": 10, "b": 0})

        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json(), {"detail": "Cannot divide by zero"})


if __name__ == "__main__":
    unittest.main()
