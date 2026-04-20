import unittest
import os
import sys

# Add the agent directory to sys.path
sys.path.append(os.path.join(os.path.dirname(__file__), '../agent'))
import node_guardian

class TestVercelGuardian(unittest.TestCase):
    def setUp(self):
        self.guardian = node_guardian.VercelNodeGuardian()

    def test_memory_pressure_logic(self):
        data = {"node_id": "n1", "condition": "MemoryPressure"}
        report = self.guardian.audit_node_health(data)
        self.assertEqual(report["status"], "ACTION_PENDING")
        self.assertIn("Vertical Scaling", report["action_planned"])

    def test_disk_pressure_logic(self):
        data = {"node_id": "n2", "condition": "DiskPressure"}
        report = self.guardian.audit_node_health(data)
        self.assertIn("Automated Cleanup", report["action_planned"])

    def test_not_ready_logic(self):
        data = {"node_id": "n3", "condition": "NotReady"}
        report = self.guardian.audit_node_health(data)
        self.assertIn("Infrastructure Recycle", report["action_planned"])

if __name__ == '__main__':
    unittest.main()
