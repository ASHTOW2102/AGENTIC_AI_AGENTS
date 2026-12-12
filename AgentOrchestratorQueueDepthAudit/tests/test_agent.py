import unittest
from agent import audit


class AgentOrchestratorQueueDepthAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"queue_depth": 100, "max_queue_depth": 10}))

    def test_ok(self):
        self.assertFalse(audit({"queue_depth": 5, "max_queue_depth": 10}))
