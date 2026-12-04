"""WP02 read-only dashboard source and rights invariants (no external dependencies)."""
import importlib.util
import json
import pathlib
import unittest

ROOT=pathlib.Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("bdh_dashboard_builder",ROOT/"dashboard/build_data.py")
module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class TestDashboard(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.snapshot=json.loads((ROOT/"dashboard/data.json").read_text(encoding="utf-8"))

    def test_exact_canonical_projection(self):
        self.assertEqual(module.build(self.snapshot),self.snapshot)

    def test_full_source_ids_and_totals(self):
        data=self.snapshot
        self.assertEqual(len(data["objects"]),528)
        self.assertEqual(sum(o["type"]=="entity" for o in data["objects"]),485)
        self.assertEqual(sum(o["type"]=="original_motif_concept" for o in data["objects"]),32)
        self.assertEqual(sum(o["type"]=="activity_prototype" for o in data["objects"]),3)
        self.assertEqual(sum(o["type"]=="book_collection" for o in data["objects"]),8)
        self.assertEqual(len({o["id"] for o in data["objects"]}),528)

    def test_source_links_resolve_to_owned_domain_registers(self):
        for o in self.snapshot["objects"]:
            if o["type"]=="original_motif_concept":
                self.assertEqual(o["source"],"creative/motifs.json")
            elif o["type"]=="book_collection":
                self.assertEqual(o["source"],"catalog/decades/collections.csv")
            elif o["type"]=="activity_prototype":
                self.assertEqual(o["source"],"production/activities.csv")
            else:
                self.assertEqual(o["source"],"records/"+o["id"]+".md")

    def test_repository_work_is_ready_and_publishing_remains_unapproved(self):
        g=self.snapshot["gate"]
        self.assertEqual(g["readiness"],"READY_FOR_WORK")
        self.assertTrue(g["work_on_repository_permitted"])
        self.assertEqual(g["production_release_readiness"],"NOT_APPROVED")
        self.assertEqual(g["image_provenance_backlog"],526)
        self.assertEqual(g["original_image_requirements"],526)
        self.assertEqual(g["original_images_confirmed"],0)
        self.assertTrue(g["wiki_remote_publication_verified"])
        self.assertRegex(g["wiki_remote_sha"],r"^[0-9a-f]{40}$")
        self.assertFalse(self.snapshot["public_deployment_authorised"])
        self.assertTrue(self.snapshot["read_only"])

    def test_no_image_bytes_or_external_image_urls(self):
        for o in self.snapshot["objects"]:
            self.assertNotIn("image_url",o)
            self.assertNotIn("image_bytes",o)
            self.assertFalse(str(o["source"]).startswith("http"))
            if o["activity"]:
                self.assertEqual(o["activity"]["status"],"prototype")
                self.assertEqual(o["activity"]["rights_review"],"PENDING")
                self.assertTrue(all(a["rights"]=="REVIEW_PENDING" for a in o["activity"]["assets"]))

    def test_html_has_no_write_privilege_or_third_party_scripts(self):
        html=(ROOT/"dashboard/index.html").read_text(encoding="utf-8")
        js=(ROOT/"dashboard/app.js").read_text(encoding="utf-8")
        self.assertIn('name="robots" content="noindex,nofollow"',html)
        self.assertIn('src="./app.js"',html)
        self.assertNotIn("<img",html)
        self.assertNotIn("fetch(\"https://",js)
        self.assertNotIn('method="post"',html.lower())
        self.assertNotIn("localStorage",js)

    def test_source_pins_and_disclosure(self):
        self.assertRegex(self.snapshot["source_revision"],r"^[0-9a-f]{40}$")
        policy=(ROOT/"docs/director/BDH-WP02-INFRASTRUCTURE-EXCEPTION-2026-12-04.md").read_text(encoding="utf-8")
        self.assertIn("INTERNAL REVIEW",policy)
        self.assertIn("NOT AUTHORISED FOR PUBLICATION",policy)
        self.assertTrue((ROOT/"dashboard/README.md").is_file())

if __name__=="__main__":
    unittest.main()
