import json
import pathlib
import subprocess
import sys
import unittest

ROOT=pathlib.Path(__file__).resolve().parents[1]

class PreconditionsTest(unittest.TestCase):
    def test_preconditions_are_computed_and_synchronized(self):
        p=subprocess.run([sys.executable,"scripts/check_wp_prerequisites.py","--check"],
                         cwd=ROOT,text=True,capture_output=True)
        self.assertEqual(p.returncode,0,p.stdout+p.stderr)

    def test_historical_image_backlog_does_not_block_repository_work(self):
        state=json.loads((ROOT/"devops/PRE_WP_STATUS.json").read_text(encoding="utf-8"))
        self.assertEqual(state["readiness"],"READY_FOR_WORK")
        self.assertTrue(state["work_on_repository_permitted"])
        self.assertEqual(state["original_images_confirmed"],0)
        self.assertEqual(state["image_provenance_backlog"],526)
        self.assertEqual(state["production_release_readiness"],"NOT_APPROVED")
        self.assertEqual(state["blockers"],[])
        p=subprocess.run([sys.executable,"scripts/check_wp_prerequisites.py","--require-ready"],
                         cwd=ROOT,text=True,capture_output=True)
        self.assertEqual(p.returncode,0,p.stdout+p.stderr)

    def test_private_or_commercial_rights_never_auto_granted(self):
        state=json.loads((ROOT/"devops/PRE_WP_STATUS.json").read_text(encoding="utf-8"))
        self.assertFalse(state["right_to_sell_granted_automatically"])
        self.assertFalse(state["automatic_private_use_permission"])
