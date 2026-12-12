import unittest
from agent import audit


class AgentHandoffLatencyAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"handoff_latency_ms": 100, "max_handoff_latency_ms": 10}))

    def test_ok(self):
        self.assertFalse(audit({"handoff_latency_ms": 5, "max_handoff_latency_ms": 10}))
