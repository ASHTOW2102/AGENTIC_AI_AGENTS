import unittest
from agent import audit


class AgentToolPermissionScopeAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"permission_scope_count": 100, "max_permission_scope_count": 10}))

    def test_ok(self):
        self.assertFalse(audit({"permission_scope_count": 5, "max_permission_scope_count": 10}))
