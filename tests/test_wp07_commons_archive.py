"""WP07 archive invariants for Commons research candidates."""
import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from archive_commons_candidates import triage,normalize_csv_safe,RUN_IDS

class ArchiveTests(unittest.TestCase):
    def test_artifacts_all_accounted_for(self):
        self.assertEqual(len(RUN_IDS),12)
        self.assertEqual(len(set(RUN_IDS)),12)
    def test_candidate_remains_unverified(self):
        r={"finding_status":"UNVERIFIED_CANDIDATE",
           "commons_file_title":"File:Original painting.jpg"}
        self.assertEqual(triage(r),"REQUIRES_EXACT_ORIGINAL_REVIEW")
    def test_non_original_and_non_image_are_flagged(self):
        for name,expected in [("File:Some work.pdf","EXCLUDE_NON_IMAGE"),
                              ("File:Batman cosplay.jpg","POSSIBLE_DERIVATIVE_REVIEW")]:
            self.assertEqual(triage({"finding_status":"UNVERIFIED_CANDIDATE",
                                      "commons_file_title":name}),expected)
    def test_unsafe_csv_fields_escaped(self):
        self.assertEqual(normalize_csv_safe("=COMMAND()"),"'=COMMAND()")
        self.assertEqual(normalize_csv_safe("+SUM(A1)"),"'+SUM(A1)")
if __name__=="__main__":
    unittest.main()
