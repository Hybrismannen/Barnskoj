"""Offline contract tests for read-only Wikimedia Commons discovery."""
import csv
import io
import pathlib
import sys
import unittest

ROOT=pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from batch_discover_commons import collect,as_csv

class CommonsBatchTests(unittest.TestCase):
    def test_candidate_metadata_is_not_provenance(self):
        record={"target_id":"BS-MOT-0001","title":"Jukebox","priority":"1"}
        def mock_fetch(term,max_results):
            self.assertEqual(term,"Jukebox")
            return [{"title":"File:Historical Jukebox.jpg","imageinfo":[
                {"url":"https://upload.wikimedia.org/example.jpg","extmetadata":{
                    "Artist":{"value":"Jane Example"},
                    "LicenseShortName":{"value":"CC BY-SA"}}}]}]
        result=collect([record],fetch=mock_fetch,delay=0)
        self.assertEqual(len(result),1)
        self.assertEqual(result[0]["finding_status"],"UNVERIFIED_CANDIDATE")
        self.assertIn("File:Historical_Jukebox.jpg",result[0]["file_page_url"])
        self.assertNotIn("SOURCE_CONFIRMED",str(result))

    def test_empty_search_remains_unverified(self):
        data=collect([{"target_id":"BS-MOT-0001","title":"Jukebox"}],
                     fetch=lambda *a,**k:[],delay=0)
        self.assertEqual(data[0]["finding_status"],"NO_HIT")

    def test_formula_in_external_metadata_is_neutralized(self):
        data=[{"target_id":"BS-MOT-0001","title":"Jukebox",
               "artist_raw":"=HYPERLINK(1)","finding_status":"UNVERIFIED_CANDIDATE"}]
        parsed=list(csv.DictReader(io.StringIO(as_csv(data))))
        self.assertEqual(parsed[0]["artist_raw"],"'=HYPERLINK(1)")

if __name__=="__main__":
    unittest.main()
