import unittest

from fastapi.testclient import TestClient

from app.main import app


class SubtractionApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.client = TestClient(app)

    def test_subtracts_two_numbers(self) -> None:
        response = self.client.post("/subtract", json={"a": 10, "b": 3})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"result": 7.0})

    def test_result_can_be_negative(self) -> None:
        response = self.client.post("/subtract", json={"a": 3, "b": 5})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"result": -2.0})


if __name__ == "__main__":
    unittest.main()
