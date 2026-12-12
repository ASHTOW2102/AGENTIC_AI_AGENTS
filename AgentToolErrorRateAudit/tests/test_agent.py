import unittest
from agent import audit


class AgentToolErrorRateAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"tool_error_rate_pct": 100, "max_tool_error_rate_pct": 10}))

    def test_ok(self):
        self.assertFalse(audit({"tool_error_rate_pct": 5, "max_tool_error_rate_pct": 10}))
