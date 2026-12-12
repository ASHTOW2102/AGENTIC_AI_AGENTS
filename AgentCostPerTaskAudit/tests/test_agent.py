import unittest
from agent import audit


class AgentCostPerTaskAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"cost_usd": 100, "cost_budget_usd": 10}))

    def test_ok(self):
        self.assertFalse(audit({"cost_usd": 5, "cost_budget_usd": 10}))
