import unittest
from fastapi.testclient import TestClient
from src.main import app

class TestMockAPIServer(unittest.TestCase):

    def setUp(self):
        self.client = TestClient(app)

    def test_read_file(self):
        response = self.client.get("/api/v1/users.json")
        self.assertEqual(response.status_code, 200)
        self.assertIn("name", response.json())

    def test_latency_multiplier(self):
        response = self.client.get("/api/v1/users.json", headers={"X-Latency-Multiplier": "2"})
        self.assertEqual(response.status_code, 200)
        self.assertIn("name", response.json())
        self.assertEqual(int(response.headers['X-Response-Time']), 4)

if __name__ == "__main__":
    unittest.main()