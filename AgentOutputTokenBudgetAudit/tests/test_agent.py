import unittest
from agent import audit


class AgentOutputTokenBudgetAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"output_tokens": 100, "output_token_budget": 10}))

    def test_ok(self):
        self.assertFalse(audit({"output_tokens": 5, "output_token_budget": 10}))
