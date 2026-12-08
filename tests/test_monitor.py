import unittest
from unittest.mock import patch
from monitor import check

class MonitorTests(unittest.TestCase):
    @patch("monitor.socket.create_connection")
    def test_reachable(self, connect):
        self.assertEqual(check({"host":"localhost","port":8000})["status"], "reachable")

    @patch("monitor.socket.create_connection", side_effect=OSError)
    def test_unreachable(self, connect):
        self.assertEqual(check({"host":"localhost","port":8000})["status"], "unreachable")

if __name__ == "__main__":
    unittest.main()
