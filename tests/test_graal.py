import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import graal


class TokenValidationTests(unittest.TestCase):
    def test_example_tokens_validate(self):
        path = Path(__file__).resolve().parents[1] / "templates" / "tokens" / "tokens.example.json"
        errors, _warnings = graal.validate_tokens(path)
        self.assertEqual(errors, [])

    def test_unresolved_alias_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "tokens.json"
            path.write_text(json.dumps({
                "color": {
                    "$type": "color",
                    "text": {"$value": "{color.palette.missing}"}
                }
            }), encoding="utf-8")
            errors, _ = graal.validate_tokens(path)
            self.assertTrue(any("unresolved alias" in item for item in errors))

    def test_token_requires_type_when_not_inherited(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "tokens.json"
            path.write_text(json.dumps({"space": {"small": {"$value": "4px"}}}), encoding="utf-8")
            errors, _ = graal.validate_tokens(path)
            self.assertTrue(any("no $type" in item for item in errors))

    def test_init_does_not_overwrite_without_force(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory)
            (target / "PRODUCT.md").write_text("keep", encoding="utf-8")
            created = graal.init_project(target, force=False)
            self.assertNotIn(target / "PRODUCT.md", created)
            self.assertEqual((target / "PRODUCT.md").read_text(encoding="utf-8"), "keep")


if __name__ == "__main__":
    unittest.main()
