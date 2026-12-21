
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ValidatorNegativeTests(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_root = Path(self.temp_dir.name)

        # Copy validation scripts.
        for filename in (
            "validate_all.py",
            "validate_manifest.py",
            "validate_tokens.py",
            "validate_package.py",
        ):
            shutil.copy2(ROOT / filename, self.test_root / filename)

        # Copy schemas and Norse package.
        shutil.copytree(
            ROOT / "schema",
            self.test_root / "schema"
        )

        shutil.copytree(
            ROOT / "packages" / "norse",
            self.test_root / "packages" / "norse"
        )

        self.manifest_path = (
            self.test_root / "packages" / "norse" / "manifest.json"
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def load_manifest(self):
        with self.manifest_path.open(encoding="utf-8") as file:
            return json.load(file)

    def save_manifest(self, manifest):
        with self.manifest_path.open("w", encoding="utf-8") as file:
            json.dump(manifest, file, indent=2)

    def run_validation(self):
        return subprocess.run(
            [sys.executable, "validate_all.py"],
            cwd=self.test_root,
            capture_output=True,
            text=True,
            check=False
        )

    def assert_validation_fails(self, result):
        self.assertNotEqual(
            result.returncode,
            0,
            msg="Expected validation to fail, but it passed."
        )

    def test_invalid_manifest_json(self):
        self.manifest_path.write_text(
            '{"manifestVersion": ',
            encoding="utf-8"
        )

        result = self.run_validation()
        self.assert_validation_fails(result)

    def test_missing_required_manifest_field(self):
        manifest = self.load_manifest()
        manifest.pop("license", None)
        self.save_manifest(manifest)

        result = self.run_validation()
        self.assert_validation_fails(result)

    def test_invalid_token_structure(self):
        token_path = (
            self.test_root
            / "packages"
            / "norse"
            / "themes"
            / "colored"
            / "tokens.json"
        )

        token_path.write_text("[]", encoding="utf-8")

        result = self.run_validation()
        self.assert_validation_fails(result)

    def test_missing_token_file(self):
        token_path = (
            self.test_root
            / "packages"
            / "norse"
            / "themes"
            / "colored"
            / "tokens.json"
        )

        token_path.unlink()

        result = self.run_validation()
        self.assert_validation_fails(result)

    def test_undefined_default_variant(self):
        manifest = self.load_manifest()
        manifest["defaultVariant"] = "nonexistent"
        self.save_manifest(manifest)

        result = self.run_validation()
        self.assert_validation_fails(result)

    def test_package_path_traversal(self):
        manifest = self.load_manifest()
        manifest["variants"]["colored"]["tokens"] = (
            "../../../../outside.json"
        )
        self.save_manifest(manifest)

        result = self.run_validation()
        self.assert_validation_fails(result)

    
    def test_symlink_path_escape(self):
        outside_file = self.test_root / "outside.json"
        outside_file.write_text("{}", encoding="utf-8")

        package_dir = (
            self.test_root / "packages" / "norse"
        )

        link = package_dir / "escape.json"

        try:
            link.symlink_to(outside_file)
        except (OSError, NotImplementedError):
            self.skipTest("Symlink creation is unavailable.")

        manifest = self.load_manifest()
        manifest["variants"]["colored"]["tokens"] = "escape.json"
        self.save_manifest(manifest)

        result = self.run_validation()
        self.assert_validation_fails(result)

    def test_missing_renderer_api_compatibility(self):
        manifest = self.load_manifest()
        manifest["compatibility"].pop("rendererApi", None)
        self.save_manifest(manifest)

        result = self.run_validation()
        self.assert_validation_fails(result)

    def test_invalid_renderer_id(self):
        manifest = self.load_manifest()
        manifest["renderer"]["id"] = "Invalid Renderer ID"
        self.save_manifest(manifest)

        result = self.run_validation()
        self.assert_validation_fails(result)

    def test_missing_optional_preview(self):
        manifest = self.load_manifest()
        manifest["variants"]["colored"]["preview"] = (
            "previews/missing.png"
        )
        self.save_manifest(manifest)

        result = self.run_validation()
        self.assert_validation_fails(result)

    def test_invalid_referenced_token_json(self):
        token_path = (
            self.test_root
            / "packages"
            / "norse"
            / "themes"
            / "colored"
            / "tokens.json"
        )

        token_path.write_text(
            '{"colors": ',
            encoding="utf-8"
        )

        result = self.run_validation()
        self.assert_validation_fails(result)



if __name__ == "__main__":
    unittest.main(verbosity=2)
