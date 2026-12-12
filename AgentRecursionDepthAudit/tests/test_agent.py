import unittest
from agent import audit


class AgentRecursionDepthAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"recursion_depth": 100, "max_recursion_depth": 10}))

    def test_ok(self):
        self.assertFalse(audit({"recursion_depth": 5, "max_recursion_depth": 10}))
