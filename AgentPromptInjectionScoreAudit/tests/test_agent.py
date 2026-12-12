import unittest
from agent import audit


class AgentPromptInjectionScoreAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"injection_risk_score": 100, "max_injection_risk_score": 10}))

    def test_ok(self):
        self.assertFalse(audit({"injection_risk_score": 5, "max_injection_risk_score": 10}))
