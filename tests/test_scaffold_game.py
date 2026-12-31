import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "scaffold_game.py"


class ScaffoldGameTests(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            text=True,
            capture_output=True,
            check=False,
        )

    def test_dry_run_lists_expected_files_without_writing(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "out"
            result = self.run_cli(
                "--genre", "driving", "--name", "Drift Lab",
                "--output", str(output), "--dry-run",
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("ServerScriptService/GameConfig.lua", result.stdout)
            self.assertFalse(output.exists())

    def test_creates_expected_starter_layout(self):
        with tempfile.TemporaryDirectory() as temp:
            result = self.run_cli(
                "--genre", "obby", "--name", "Sky Steps",
                "--output", temp,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            project = Path(temp) / "sky-steps"
            expected = [
                "README.md",
                "ServerScriptService/GameConfig.lua",
                "ServerScriptService/GameBootstrap.server.lua",
                "ServerScriptService/Gameplay.server.lua",
                "StarterPlayer/StarterPlayerScripts/ClientBootstrap.client.lua",
            ]
            for relative in expected:
                self.assertTrue((project / relative).is_file(), relative)

    def test_refuses_to_overwrite_existing_project(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp) / "test-game"
            project.mkdir()
            sentinel = project / "keep.txt"
            sentinel.write_text("preserve me", encoding="utf-8")
            result = self.run_cli(
                "--genre", "tycoon", "--name", "Test Game",
                "--output", temp,
            )
            self.assertEqual(result.returncode, 2)
            self.assertEqual(sentinel.read_text(encoding="utf-8"), "preserve me")

    def test_rejects_name_that_produces_empty_slug(self):
        with tempfile.TemporaryDirectory() as temp:
            result = self.run_cli(
                "--genre", "obby", "--name", "___", "--output", temp,
            )
            self.assertEqual(result.returncode, 2)
            self.assertEqual(list(Path(temp).iterdir()), [])

    def test_preserves_unicode_folder_names(self):
        for name, slug in (("खेल", "खेल"), ("Café", "café")):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as temp:
                result = self.run_cli("--genre", "obby", "--name", name, "--output", temp)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertTrue((Path(temp) / slug).is_dir())

    def test_rejects_unknown_genre(self):
        result = self.run_cli("--genre", "battle-royale", "--name", "Test")
        self.assertNotEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
