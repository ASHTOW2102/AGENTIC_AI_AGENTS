import unittest
from agent import audit


class AgentPlanningStepCountAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"planning_steps": 100, "max_planning_steps": 10}))

    def test_ok(self):
        self.assertFalse(audit({"planning_steps": 5, "max_planning_steps": 10}))
