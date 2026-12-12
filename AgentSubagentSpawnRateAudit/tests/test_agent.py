import unittest
from agent import audit


class AgentSubagentSpawnRateAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"subagents_spawned": 100, "max_subagents": 10}))

    def test_ok(self):
        self.assertFalse(audit({"subagents_spawned": 5, "max_subagents": 10}))
