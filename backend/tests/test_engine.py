import sys, unittest
sys.path.insert(0, "backend")
from app.engine import *

class HealingLoop(unittest.TestCase):
    def test_healthy_service_no_incident(self):
        self.assertEqual(run_healing_loop([ServiceHealth("api", .01, 120)], AutonomyMode.FULL_AUTO), [])
    def test_cache_stampede_diagnosed(self):
        inc = run_healing_loop([ServiceHealth("api", .4, 2000, cache_hit_rate=.2)], AutonomyMode.APPROVAL_GATE)[0]
        self.assertEqual((inc.fault, inc.status), ("cache_stampede", "awaiting_approval"))
    def test_observe_only_changes_nothing(self):
        inc = run_healing_loop([ServiceHealth("worker", .01, 100, queue_depth=5000)], AutonomyMode.OBSERVE_ONLY)[0]
        self.assertEqual((inc.fault, inc.status), ("queue_backlog", "observed"))
    def test_verify_after_repair(self):
        inc = run_healing_loop([ServiceHealth("api", .4, 2000, cache_hit_rate=.2)], AutonomyMode.FULL_AUTO)[0]
        self.assertEqual(verify(inc, ServiceHealth("api", .01, 150)).status, "verified")

if __name__ == "__main__": unittest.main()
