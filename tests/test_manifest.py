import copy
import unittest
from pathlib import Path
from validate_manifest import read_json, validate_manifest

ROOT = Path(__file__).resolve().parents[1]

class ManifestTests(unittest.TestCase):
    def setUp(self):
        self.fixture = read_json(ROOT / "examples/demo-manifest.json")
    def test_valid(self):
        self.assertTrue(validate_manifest(self.fixture))
    def test_unknown_version(self):
        self.fixture["schema_version"] = "9.0.0"
        self.assertFalse(validate_manifest(self.fixture))
    def test_extra_memory_payload(self):
        self.fixture["memory"] = "not accepted"
        self.assertFalse(validate_manifest(self.fixture))
    def test_real_mode(self):
        self.fixture["mode"] = "production"
        self.assertFalse(validate_manifest(self.fixture))
    def test_consent_claim(self):
        self.fixture["consent_status"] = "granted"
        self.assertFalse(validate_manifest(self.fixture))
    def test_duplicate_section(self):
        self.fixture["sections"] *= 2
        self.assertFalse(validate_manifest(self.fixture))
    def test_nonfixture_id(self):
        self.fixture["package_id"] = "person-record"
        self.assertFalse(validate_manifest(self.fixture))
    def test_empty_sections(self):
        self.fixture["sections"] = []
        self.assertFalse(validate_manifest(self.fixture))
    def test_unknown_section(self):
        self.fixture["sections"] = ["credentials"]
        self.assertFalse(validate_manifest(self.fixture))
    def test_missing_field(self):
        del self.fixture["mode"]
        self.assertFalse(validate_manifest(self.fixture))

if __name__ == "__main__":
    unittest.main()
