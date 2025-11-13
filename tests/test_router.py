import unittest
from src.container_service.router import app

class TestRouter(unittest.TestCase):

    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_home(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Welcome to the Container Service', response.data)

    def test_invalid_route(self):
        response = self.app.get('/invalid-route')
        self.assertEqual(response.status_code, 404)

    # Add more tests for other routes as needed

if __name__ == '__main__':
    unittest.main()