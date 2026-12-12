import unittest
from agent import audit


class AgentToolCallRateLimitAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"tool_calls_per_minute": 100, "max_tool_calls_per_minute": 10}))

    def test_ok(self):
        self.assertFalse(audit({"tool_calls_per_minute": 5, "max_tool_calls_per_minute": 10}))
