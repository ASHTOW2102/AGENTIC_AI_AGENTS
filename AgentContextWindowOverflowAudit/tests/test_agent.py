import unittest
from agent import audit


class AgentContextWindowOverflowAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"context_tokens_used": 100, "context_window_limit": 10}))

    def test_ok(self):
        self.assertFalse(audit({"context_tokens_used": 5, "context_window_limit": 10}))
