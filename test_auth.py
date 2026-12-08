import unittest
from auth_service import AuthService

class TestAuthService(unittest.TestCase):
    def test_registration(self):
        auth = AuthService()
        res = auth.register_user("rujman@nust.edu.pk", "SecurePass123!")
        self.assertEqual(res["status"], "SUCCESS")

if __name__ == "__main__":
    unittest.main()