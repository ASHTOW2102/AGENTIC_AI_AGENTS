import unittest
from agent import audit


class AgentMemoryLeakGrowthAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"memory_mb_used": 100, "memory_limit_mb": 10}))

    def test_ok(self):
        self.assertFalse(audit({"memory_mb_used": 5, "memory_limit_mb": 10}))
