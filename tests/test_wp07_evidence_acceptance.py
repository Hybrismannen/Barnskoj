"""WP07 acceptance tests: prevent unverified evidence and rights auto-promotion."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from audit_provenance_evidence import audit,evidence_check

class EvidenceAcceptanceTests(unittest.TestCase):
    def test_existing_registry_is_526_and_zero_confirmed(self):
        report=audit()
        self.assertEqual(report["total_targets"],526)
        self.assertEqual(report["unique_target_ids"],526)
        self.assertEqual(report["evidence_submissions"],0)
        self.assertEqual(report["evidence_packages_structurally_complete"],0)
        self.assertEqual(report["canonical_original_provenance_confirmed"],0)
        self.assertFalse(report["production_release_authorized"])
        self.assertFalse(report["automatic_canonical_promotion"])
        self.assertEqual(report["unknown_evidence_target_ids"],[])

    def test_incomplete_or_same_reviewer_fails(self):
        bare={"evidence_id":"EVID-1","source_page_url":"https://example.org/object",
              "reviewer":"A","independent_verifier":"A",
              "original_image_identity_attested":"YES",
              "source_document_examined":"YES","rights_review_status":"HOLD"}
        errors=evidence_check(bare)
        self.assertIn("independent_verifier_must_differ",errors)
        self.assertIn("exact_original_file_url",errors)
        self.assertIn("creator_or_photographer",errors)
        self.assertIn("archive_object_reference",errors)

    def test_fully_attested_source_can_be_reviewable_not_auto_approved(self):
        package=dict(evidence_id="EVID-1",target_id="BS-CHAR-0011",
          source_page_url="https://example.org/object",
          exact_original_file_url="https://example.org/media.jpg",
          creator_or_photographer="Creator",archive_object_reference="Collection:123",
          visual_identity_evidence_url="https://example.org/visual-comparison",
          visual_identity_notes="Original model appears in object image",
          source_examination_notes="Original source metadata was examined",
          reviewer="Reviewer A",independent_verifier="Verifier B",
          reviewed_at="2026-12-04T12:00:00+01:00",
          verified_at="2026-12-04T13:00:00+01:00",
          original_image_identity_attested="YES",source_document_examined="YES",
          rights_review_status="HOLD",rights_document_url="",human_decision_ref="")
        self.assertEqual(evidence_check(package),[])
        package["rights_review_status"]="CLEARED_WITH_DECISION"
        self.assertIn("rights_clearance_lacks_documented_decision",evidence_check(package))

    def test_strict_gate_remains_blocked(self):
        process=subprocess.run([sys.executable,str(ROOT/"scripts/audit_provenance_evidence.py"),
          "--require-all-packages","--require-coverage"],capture_output=True,text=True,cwd=ROOT)
        self.assertEqual(process.returncode,2,process.stderr)
        self.assertFalse(json.loads(process.stdout)["production_release_authorized"])

if __name__=="__main__":
    unittest.main()
