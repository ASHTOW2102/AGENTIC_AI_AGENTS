import unittest
from agent import audit


class AgentRetryStormAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"retry_count": 100, "max_retries": 10}))

    def test_ok(self):
        self.assertFalse(audit({"retry_count": 5, "max_retries": 10}))
