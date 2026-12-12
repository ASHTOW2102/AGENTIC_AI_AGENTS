import unittest
from agent import audit


class AgentConversationTurnLimitAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"turn_count": 100, "max_turn_count": 10}))

    def test_ok(self):
        self.assertFalse(audit({"turn_count": 5, "max_turn_count": 10}))
