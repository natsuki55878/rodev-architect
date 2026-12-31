import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

from scripts.generate_system import SYSTEMS, build_files, main


class GenerateSystemTests(unittest.TestCase):
    def test_every_system_has_server_script_and_setup(self):
        for system, info in SYSTEMS.items():
            with self.subTest(system=system):
                files = build_files(system, "Test Project")
                self.assertIn("ServerScriptService/GeneratedSystem.server.lua", files)
                self.assertIn(info["title"], files["README.md"])
                self.assertIn("--!strict", files["ServerScriptService/GeneratedSystem.server.lua"])

    def test_tycoon_setup_documents_plot_minimum_and_cell_sizing(self):
        readme = build_files("tycoon-purchase", "Test Tycoon")["README.md"]
        self.assertIn("largest template's footprint plus 8 studs", readme)
        self.assertIn("largest template footprint", readme)
        self.assertIn("fixed-size cells", readme)

    def test_dry_run_does_not_write(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "test-project"
            result = main(["--system", "obby-checkpoints", "--name", "Test Project",
                           "--output", directory, "--dry-run"])
            self.assertEqual(result, 0)
            self.assertFalse(target.exists())

    def test_creates_expected_files(self):
        with tempfile.TemporaryDirectory() as directory:
            result = main(["--system", "simulator-reward", "--name", "Reward Test",
                           "--output", directory])
            self.assertEqual(result, 0)
            target = Path(directory) / "reward-test"
            self.assertTrue((target / "README.md").is_file())
            self.assertTrue((target / "ServerScriptService/GeneratedSystem.server.lua").is_file())

    def test_rejects_name_that_produces_empty_slug(self):
        with tempfile.TemporaryDirectory() as directory:
            result = main(["--system", "obby-checkpoints", "--name", "___",
                           "--output", directory])
            self.assertEqual(result, 2)
            self.assertEqual(list(Path(directory).iterdir()), [])

    def test_preserves_unicode_folder_names(self):
        for name, slug in (("खेल", "खेल"), ("Café", "café")):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as directory:
                result = main(["--system", "obby-checkpoints", "--name", name,
                               "--output", directory])
                self.assertEqual(result, 0)
                self.assertTrue((Path(directory) / slug).is_dir())

    def test_failed_write_removes_staging_folder(self):
        with tempfile.TemporaryDirectory() as directory:
            with patch("pathlib.Path.write_text", side_effect=OSError("simulated write failure")):
                result = main(["--system", "obby-checkpoints", "--name", "Broken Write",
                               "--output", directory])
            self.assertEqual(result, 1)
            self.assertEqual(list(Path(directory).iterdir()), [])

    def test_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "protected"
            target.mkdir()
            marker = target / "keep.txt"
            marker.write_text("keep", encoding="utf-8")
            result = main(["--system", "driving-spawn", "--name", "Protected",
                           "--output", directory])
            self.assertEqual(result, 2)
            self.assertEqual(marker.read_text(encoding="utf-8"), "keep")


if __name__ == "__main__":
    unittest.main()
