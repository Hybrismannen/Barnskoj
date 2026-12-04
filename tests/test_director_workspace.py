"""Read-only Barnskoj Director UX integration checks.

These checks distinguish open repository work from unapproved asset publication.
"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from director_status import snapshot, to_markdown  # noqa: E402


class DirectorWorkspaceTests(unittest.TestCase):
    def test_real_snapshot_has_separated_work_and_release_status(self):
        state = snapshot()
        self.assertEqual(state["schema"], "barnskoj.director_status/v1")
        self.assertEqual(state["overview"]["research_entities"], 485)
        self.assertEqual(state["overview"]["activity_prototypes"], 3)
        self.assertEqual(state["overview"]["published_print_assets"], 0)
        self.assertEqual(state["risks"]["new_work_round_gate"], "READY_FOR_WORK")
        self.assertEqual(state["risks"]["wiki_remote_publication_verified"],
                         json.loads((ROOT / "devops/PRE_WP_STATUS.json").read_text(encoding="utf-8"))["wiki_remote_publication_verified"])
        self.assertEqual(state["risks"]["image_provenance_needed"], 526)
        self.assertEqual(state["risks"]["image_provenance_confirmed"], 0)
        self.assertFalse(state["systems"]["product_release_granted"])
        self.assertFalse(state["systems"]["runtime_verified"])

    def test_status_is_json_read_only(self):
        output = subprocess.run(
            [sys.executable, str(ROOT / "scripts/director_status.py"), "--json"],
            cwd=ROOT, capture_output=True, text=True, check=True
        )
        self.assertEqual(json.loads(output.stdout), snapshot())

    def test_summary_is_honest(self):
        summary = to_markdown(snapshot())
        self.assertIn("NOT LIVE", summary)
        self.assertIn("READY_FOR_WORK", summary)
        self.assertIn("0 / 526", summary)
        self.assertIn(f"**Wiki remote verified:** {str(snapshot()['risks']['wiki_remote_publication_verified']).lower()}", summary)

    def test_fail_closed_if_readiness_claim_contradicts_sources(self):
        with tempfile.TemporaryDirectory() as work:
            folder = Path(work)
            (folder / "discovery").mkdir()
            (folder / "devops").mkdir()
            metrics = json.loads((ROOT / "discovery/metrics.json").read_text(encoding="utf-8"))
            gate = json.loads((ROOT / "devops/PRE_WP_STATUS.json").read_text(encoding="utf-8"))
            gate["readiness"] = "READY_FOR_WORK"
            gate["work_on_repository_permitted"] = False
            (folder / "discovery/metrics.json").write_text(json.dumps(metrics), encoding="utf-8")
            (folder / "devops/PRE_WP_STATUS.json").write_text(json.dumps(gate), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Inconsistent READY_FOR_WORK claim"):
                snapshot(folder)

    def test_fail_closed_if_research_grades_do_not_match_entities(self):
        with tempfile.TemporaryDirectory() as work:
            folder = Path(work)
            (folder / "discovery").mkdir()
            (folder / "devops").mkdir()
            metrics = json.loads((ROOT / "discovery/metrics.json").read_text(encoding="utf-8"))
            metrics["research_grades"]["Q0"] += 1
            gate = json.loads((ROOT / "devops/PRE_WP_STATUS.json").read_text(encoding="utf-8"))
            (folder / "discovery/metrics.json").write_text(json.dumps(metrics), encoding="utf-8")
            (folder / "devops/PRE_WP_STATUS.json").write_text(json.dumps(gate), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Research grade total"):
                snapshot(folder)

    def test_home_and_guide_are_task_first_and_linked(self):
        home = (ROOT / "README.md").read_text(encoding="utf-8")
        guide = (ROOT / "docs/director/START_HERE.md").read_text(encoding="utf-8")
        self.assertIn("docs/director/START_HERE.md", home)
        for label in ("Översikt", "Arbete", "Beslut", "Risker", "System", "Evidens"):
            self.assertIn(label, guide)
        self.assertIn("READY_FOR_WORK", guide)
        self.assertIn("inte", guide)
        self.assertIn("scripts/director_status.py", guide)

    def test_local_markdown_links_resolve(self):
        import re
        guide_path = ROOT / "docs/director/START_HERE.md"
        text = guide_path.read_text(encoding="utf-8")
        links = re.findall(r"\]\(([^)]+)\)", text)
        bad = []
        for link in links:
            if "://" in link or link.startswith("#"):
                continue
            target = link.split("#", 1)[0].split("?", 1)[0]
            if target and not (guide_path.parent / target).exists():
                bad.append(link)
        self.assertFalse(bad, f"Missing local links: {bad}")


if __name__ == "__main__":
    unittest.main()
